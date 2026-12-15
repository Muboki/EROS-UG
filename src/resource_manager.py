"""One authoritative inventory per simulation run."""


class Inventory:
    def __init__(self, rows):
        self.units = {}
        self.assignments = {}
        for row in rows:
            identifier = row["id"]
            if identifier in self.units:
                raise ValueError(f"Duplicate unit: {identifier}")
            self.units[identifier] = dict(row)

    def available_ambulances(self):
        """Scan all u units in O(u) time."""
        for unit in self.units.values():
            if unit["kind"] == "ambulance" and unit["status"] == "available":
                yield unit

    def reserve(self, unit_id, case):
        """One dispatcher serialises reservations. Expected O(1) time."""
        unit = self.units[unit_id]
        if case in self.assignments or unit["status"] != "available":
            raise ValueError("Case or unit already assigned")
        unit["status"] = "busy"
        self.assignments[case] = unit_id
