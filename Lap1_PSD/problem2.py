total_seconds = 9875
hours = total_seconds // 3600
remainder = total_seconds % 3600
minutes = remainder // 60
remainder_2 = remainder % 60
seconds = remainder_2

print("9875 seconds = ",hours,"h ",minutes," m ",seconds," s")
