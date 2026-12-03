"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start=[]
        end=[]
        for i in intervals:
            start.append(i.start)
            end.append(i.end)
        start.sort()
        end.sort()
        s=0
        e=0
        count=0
        maxi=0
        while s<len(intervals):
            if start[s]<end[e]:
                count+=1
                maxi=max(count,maxi)
                s+=1
            else:
                e+=1
                count-=1
        return maxi



