"""

731. My Calendar II
Medium

You are implementing a program to use as your calendar. We can add a new event if adding the event will not cause a triple booking.

A triple booking happens when three events have some non-empty intersection (i.e., some moment is common to all the three events.).

The event can be represented as a pair of integers startTime and endTime that represents a booking on the half-open interval [startTime, endTime), the range of real numbers x such that startTime <= x < endTime.

Implement the MyCalendarTwo class:

MyCalendarTwo() Initializes the calendar object.
boolean book(int startTime, int endTime) Returns true if the event can be added to the calendar successfully without causing a triple booking. Otherwise, return false and do not add the event to the calendar.

Example 1:

Input
["MyCalendarTwo", "book", "book", "book", "book", "book", "book"]
[[], [10, 20], [50, 60], [10, 40], [5, 15], [5, 10], [25, 55]]
Output
[null, true, true, true, false, true, true]

Explanation
MyCalendarTwo myCalendarTwo = new MyCalendarTwo();
myCalendarTwo.book(10, 20); // return True, The event can be booked.
myCalendarTwo.book(50, 60); // return True, The event can be booked.
myCalendarTwo.book(10, 40); // return True, The event can be double booked.
myCalendarTwo.book(5, 15);  // return False, The event cannot be booked, because it would result in a triple booking.
myCalendarTwo.book(5, 10); // return True, The event can be booked, as it does not use time 10 which is already double booked.
myCalendarTwo.book(25, 55); // return True, The event can be booked, as the time in [25, 40) will be double booked with the third event, the time [40, 50) will be single booked, and the time [50, 55) will be double booked with the second event.

Constraints:

0 <= start < end <= 10^9
At most 1000 calls will be made to book.

"""

# V0
# IDEA : SCAN LINE (SWEEP LINE OVER BOUNDARY DELTAS)
#
#   Record each booking as +1 at its start and -1 at its end, keyed by time.
#   Walking the keys in ascending order and summing the deltas gives how many
#   bookings are active on each stretch between two boundaries. A new booking
#   is legal exactly when that running count never reaches 3.
#
#   So: add the new booking's deltas tentatively, sweep, and if any point hits
#   3, undo the two deltas and return False.
#
#   Intervals are half-open [start, end): at a time where one booking ends and
#   another starts, the -1 and +1 sit on the SAME key and cancel before the
#   check, so touching bookings never count as overlapping.
#
#   e.g. booked [10,20), [10,40); try [5,15)
#        deltas 5:+1 10:+2 15:-1 20:-1 40:-1
#        running 1 -> 3  -> triple booking at [10,15) -> undo, False
#
# time = O(n log n) per book call (sort the boundaries), n = bookings so far
# space = O(n)
class MyCalendarTwo(object):

    MAX_OVERLAP = 2  # double booking is allowed, triple is not

    def __init__(self):
        # time -> net change in the number of active bookings at that time
        self.delta = {}

    def book(self, startTime, endTime):
        """
        :type startTime: int
        :type endTime: int
        :rtype: bool
        """
        # tentatively add the booking
        self._add(startTime, 1)
        self._add(endTime, -1)

        # sweep the boundaries left to right, tracking active bookings
        active = 0
        for time in sorted(self.delta):
            active += self.delta[time]
            # NOTE !!! check right after applying a key's delta: `active` is the
            #          count on the stretch that starts at `time`
            if active > self.MAX_OVERLAP:
                # roll back, so a rejected booking leaves no trace
                self._add(startTime, -1)
                self._add(endTime, 1)
                return False

        return True

    def _add(self, time, change):
        """Apply `change` at `time`, dropping keys whose net delta is 0."""
        new_value = self.delta.get(time, 0) + change
        if new_value == 0:
            del self.delta[time]
        else:
            self.delta[time] = new_value


# V1
# https://blog.csdn.net/fuxuemingzhu/article/details/82820204
# IDEA : TWO LISTS - BOOKED INTERVALS + DOUBLE-BOOKED INTERVALS
#
#   Keep every accepted booking, plus every stretch that is already covered
#   twice. A new booking is a triple booking iff it overlaps a double-booked
#   stretch. Otherwise accept it, and record its overlap with each existing
#   booking as a new double-booked stretch.
#
#   Two half-open intervals [a, b) and [c, d) overlap iff max(a, c) < min(b, d);
#   that max/min pair is also the overlap itself.
#
#   NOTE : no sort per call, so in practice it is as fast as V0 at n <= 1000;
#          V0 is the one that generalises (LC 732 asks for the max overlap)
#
# time = O(n) per book call, n = bookings so far (the double-booked list is O(n^2)
#        in the worst case, but stays small in practice)
# space = O(n^2) worst case
class MyCalendarTwo2(object):

    def __init__(self):
        # every accepted booking, as (start, end)
        self.booked = []
        # every stretch already covered by exactly two bookings
        self.double_booked = []

    def book(self, startTime, endTime):
        """
        :type startTime: int
        :type endTime: int
        :rtype: bool
        """
        # a third booking on a double-booked stretch is not allowed
        for start, end in self.double_booked:
            if max(start, startTime) < min(end, endTime):
                return False

        # accept: each overlap with an existing booking is now double-booked
        for start, end in self.booked:
            overlap_start = max(start, startTime)
            overlap_end = min(end, endTime)
            if overlap_start < overlap_end:
                self.double_booked.append((overlap_start, overlap_end))

        self.booked.append((startTime, endTime))
        return True


# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)
