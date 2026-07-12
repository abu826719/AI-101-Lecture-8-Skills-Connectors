from __future__ import annotations

import unittest

from hr_leave_workflow.skill import HRLeaveApplicationSkill


class HRLeaveSkillTests(unittest.TestCase):
    def test_report_flags_posted_and_exceeded_balance(self) -> None:
        records = [
            {
                "employee_id": "E-1",
                "employee_name": "Ali",
                "department": "Production",
                "leave_type": "Annual",
                "from_date": "2026-07-01",
                "to_date": "2026-07-03",
                "days": "3",
                "status": "Pending",
                "annual_leave_balance": "2",
            },
            {
                "employee_id": "E-2",
                "employee_name": "Sana",
                "department": "Accounts",
                "leave_type": "Monthly",
                "from_date": "2026-07-05",
                "to_date": "2026-07-05",
                "days": "1",
                "status": "Posted",
                "annual_leave_balance": "8",
            },
        ]
        output = HRLeaveApplicationSkill().run(records)
        self.assertIn("annual leave usage exceeds available balance", output)
        self.assertIn("already posted", output)
        self.assertIn("Review exceptions before posting", output)


if __name__ == "__main__":
    unittest.main()

