import json
import time
from datetime import datetime


# Seconds since epoch
class SubtractTooFar(Exception):
    pass

class PushupManager:
    def __init__(self, db_file="/Users/akshaykumar/Code/Project/pushups-interest/pushups.json"):
        self.db_file = db_file
        self.load_db()

    def load_db(self):
        try:
            with open(self.db_file, "r") as f:
                self.db = json.load(f)
        except FileNotFoundError:
            self.db = {"base": 0, "interest": 0, "rate": 0, "last_updated": int(time.time())}

    def save_db(self):
        with open(self.db_file, "w") as f:
            json.dump(self.db, f, indent=4)

    def get_calculation(self, typ, amt, op):
        """
        Returns the current value of the specified type (base or interest).
        """
        if op == "add":
            new = self.db.get(typ, 0) + amt
            msg = "Going to add {} to {}. New value: {}".format(amt, typ, new)
        else:
            new = max(self.db.get(typ, 0) - amt, 0)
            msg = "Going to subtract {} from {}. New value: {}".format(amt, typ, new)
        return msg
    def operation(self, value, typ="base", add=True):
        # subtract too much ->
        # operation w/ non-int ->
        # DID NOT ERROR HANDLING for FILE NOT FOUND

        msg = ""
        res = 0
        try:
            old = self.db.get(typ, 0)
            if add:
                self.db[typ] += value
                # msg = "Added {} to {}. New value: {}".format(value, typ, self.db[typ])
            else:
                if self.db[typ] - value < 0:
                    raise SubtractTooFar("Cannot subtract more than current base value.")
                self.db[typ] -= value
                # msg = "Subtracted {} from {}. New value: {}".format(value, typ, self.db[typ])
            msg += "Operation successful."
        except SubtractTooFar as e:
            self.db[typ] = 0
            msg = f"{typ.title()} value cannot go below zero. Resetting to 0."
        finally:
            with open("pushups.json", "w") as f:
                json.dump(self.db, f, indent=4)
            return msg

    def compute_interest(self):
        principal = self.db.get("base", 0) + self.db.get("interest", 0)
        rate = self.db.get("rate", 0)
        days = self.delta()
        return int((principal * (1 + rate) ** days) - principal )

    def handle_interest(self, add=True):
        if self.delta() == 0:
            return "No interest to compute today."

        self.db["interest"] += self.compute_interest()
        self.db["last_updated"] = datetime.now().strftime("%Y-%m-%d")
        self.save_db()
        return "Interest computed and added to base."


    def delta(self):
        curr = datetime.now().date()
        prev = datetime.strptime(self.db.get("last_updated", curr), "%Y-%m-%d").date()
        return (curr - prev).days