import unittest

from scraper.ats import is_internship_title


class InternshipTitles(unittest.TestCase):
    def test_program_staff_are_not_applicants(self):
        self.assertFalse(is_internship_title("Radiologic Technology Program Director"))
        self.assertFalse(is_internship_title("Internship Program Director"))
        self.assertTrue(is_internship_title("Summer Technology Program Intern"))
        self.assertTrue(is_internship_title("Technology Program"))
