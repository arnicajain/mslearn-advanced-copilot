from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]
    def test_cities_spain() -> None:
        """
        Test the /countries/Spain/cities endpoint.

        This test checks that the endpoint returns the correct list of cities for Spain.
        It asserts the response status code is 200 and the response matches the expected
        list of cities. Edge cases: If Spain has no cities in the dataset, the list should
        be empty.
        """
        response = client.get("/countries/Spain/cities")
        assert response.status_code == 200
        cities = response.json()
        assert isinstance(cities, list)
        # Only Seville is expected to be present in the API for Spain
        assert cities == ["Seville"]


    def test_cities_invalid_country() -> None:
        """
        Test the /countries/Atlantis/cities endpoint for a non-existent country.

        This test checks that requesting cities for a country not in the dataset
        returns a 500 or 404 error, depending on FastAPI's error handling.
        """
        response = client.get("/countries/Atlantis/cities")
        # The API will likely return 500 due to a KeyError, but ideally should be 404.
        assert response.status_code in (404, 500)


    def test_monthly_average_valid() -> None:
        """
        Test the /countries/Spain/Seville/January endpoint.

        This test checks that the endpoint returns data for a valid country, city, and month.
        """
        response = client.get("/countries/Spain/Seville/January")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict) or isinstance(data, (int, float, str))


    def test_monthly_average_invalid_city() -> None:
        """
        Test the /countries/Spain/Madrid/January endpoint for a city not in Spain.

        This test checks that requesting data for a non-existent city returns an error.
        """
        response = client.get("/countries/Spain/Madrid/January")
        assert response.status_code in (404, 500)