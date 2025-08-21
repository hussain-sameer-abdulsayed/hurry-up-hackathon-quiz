def find_missing_ranges(frames: list[int]) -> dict:
   n = len(frames)
   for i in range(n):
      for j in range(0, n- i - 1):
         if frames[j] > frames[j + 1]:
            frames[j], frames[j + 1] = frames[j + 1], frames[j]
   gaps = []
   longest_gap = None
   missing_count = 0
   old_missing = 0
   for i in range(1, len(frames)):
      missing = frames[i] - frames[i - 1]
      if missing > 1:
         missed_value = [frames[i - 1] + 1, frames[i] - 1]
         gaps.append(missed_value)
         missing_count += missing-1
         if missing > old_missing:
            longest_gap = missed_value
            old_missing = missing
   return dict(gaps = gaps, longest_gap = longest_gap, missing_count = missing_count)
frames = [1,2,3,5,6,10,11,16]
print(find_missing_ranges(frames))