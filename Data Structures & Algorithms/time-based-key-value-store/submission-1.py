class TimeMap:

    def __init__(self):
        self.histories: dict[str, List[(int, str)]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.histories.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        history = self.histories.get(key)
        if history is None:
            return ""
        
        result = ""

        left, right = 0, len(history) - 1

        while left <= right:
            mid = (left + right) // 2

            saved_timestamp, saved_value = history[mid]

            if saved_timestamp <= timestamp:
                result = saved_value
                left = mid + 1
            else:
                right = mid - 1
        return result
        
