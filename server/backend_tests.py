import unittest
from common.core import app, manager
from models.healthcare import Healthcare
from models.housing import Housing
from models.jobs import Jobs
import routes.views

# These unit tests were influenced by Park-Dex and MetroPulse

class Tests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def testInvalidRoute(self):
        with self.client:
            response = self.client.get("/test")
            self.assertEqual(response.status_code, 404)

    def testGetHealthcarePagination(self):
        with self.client:
            response = self.client.get("/api/healthcare?page[size]=25&page[number]=1")
            self.assertEqual(response.status_code, 200)
            data = response.json["data"]
            self.assertEqual(len(data), 25)

    def testGetHousingPagination(self):
        with self.client:
            response = self.client.get("/api/housing?page[number]=1&page[size]=25")
            self.assertEqual(response.status_code, 200)
            data = response.json["data"]
            self.assertEqual(len(data), 25)

    def testGetJobsPagination(self):
        with self.client:
            response = self.client.get("/api/jobs?page[number]=4&page[size]=25")
            self.assertEqual(response.status_code, 200)
            data = response.json["data"]
            self.assertEqual(len(data), 25)

    def testGetAllHealthcareInstances(self):
        with self.client:
            response = self.client.get("/api/healthcare")
            self.assertEqual(response.status_code, 200)
            data = response.json["meta"]['total']
            self.assertEqual(data, 61)

    def testGetAllHousingInstances(self):
        with self.client:
            response = self.client.get("/api/housing")
            self.assertEqual(response.status_code, 200)
            data = response.json["meta"]['total']
            self.assertEqual(data, 900)

    def testGetAllJobsInstances(self):
        with self.client:
            response = self.client.get("/api/jobs")
            self.assertEqual(response.status_code, 200)
            data = response.json["meta"]['total']
            self.assertEqual(data, 719)

    def testGetHealthcareInstance(self):
        with self.client:
            response = self.client.get("/api/healthcare/1")
            self.assertEqual(response.status_code, 200)
            data = response.json["data"]['attributes']
            self.assertEqual(data["ftype"], "va_facilities")
            self.assertEqual(data["city"], "Jersey City")
            self.assertEqual(data["name"], "Jersey City VA Clinic")

    def testGetHousingInstance(self):
        with self.client:
            response = self.client.get("/api/housing/1")
            self.assertEqual(response.status_code, 200)
            data = response.json["data"]['attributes']
            self.assertEqual(data["address"], "2319 3 AVENUE, Manhattan, 10035")
            self.assertEqual(data["borough"], "Manhattan")
            self.assertEqual(len(data), 15)

    def testGetJobInstance(self):
        with self.client:
            response = self.client.get("/api/jobs/3")
            self.assertEqual(response.status_code, 200)
            data = response.json["data"]['attributes']
            self.assertEqual(data["location"], "Wards Island, N.Y.")
            self.assertEqual(len(data), 18)

if __name__ == "__main__":
    with app.app_context():
        manager.create_api(Healthcare)
        manager.create_api(Housing)
        manager.create_api(Jobs)
    unittest.main()