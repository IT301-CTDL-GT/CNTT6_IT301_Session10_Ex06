import unittest

from lo_trinh import Route


class RouteInsertTests(unittest.TestCase):
    def test_insert_into_empty_route(self):
        route = Route()

        route.insert(0, "Đón khách")

        self.assertEqual(route.stops(), ["Đón khách"])
        self.assertEqual(route.moves, 0)

    def test_insert_when_storage_is_full_resizes_and_keeps_stops(self):
        route = Route()
        for stop in ("A", "B", "C", "D"):
            route.append(stop)
        old_capacity = route._capacity

        route.insert(1, "X")

        self.assertEqual(route.stops(), ["A", "X", "B", "C", "D"])
        self.assertEqual(route._capacity, old_capacity * 2)
        self.assertEqual(route.moves, 3)

    def test_negative_indexes_follow_list_insert_rules(self):
        route = Route()
        for stop in ("A", "B", "C"):
            route.append(stop)

        route.insert(-1, "X")
        route.insert(-99, "Y")

        self.assertEqual(route.stops(), ["Y", "A", "B", "X", "C"])

    def test_index_past_end_inserts_at_end_without_shifting(self):
        route = Route()
        for stop in ("A", "B"):
            route.append(stop)

        route.insert(99, "C")

        self.assertEqual(route.stops(), ["A", "B", "C"])
        self.assertEqual(route.moves, 0)


if __name__ == "__main__":
    unittest.main()
