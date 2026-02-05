class PointsForPlace:
    points = 0

    @staticmethod
    def get_points_for_place(place: int):
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
            return 0
        elif place < 1:
            print('Спортсмен не может занять нулевое или отрицательное место')
            return 0
        else:
            points = 101 - place
        return int(points)


class PointsForMeters:
    points = 0

    @staticmethod
    def get_points_for_meters(meters):
        if meters < 0:
            print(f"Количество метров не может быть отрицательным")
            return 0
        else:
            points = meters * 0.5
        return int(points)


class TotalPoints(PointsForPlace, PointsForMeters):
    points = 0

    def get_total_points(self, meters, place):
        place_result = self.get_points_for_place(place)
        meters_result = self.get_points_for_meters(meters)
        return place_result + meters_result


points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10))
