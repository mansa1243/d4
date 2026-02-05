friend_a = {"Python", "Cooking", "Hiking", "Movies"}
friend_b = {"Hiking", "Gaming", "Photography", "Python"}

print("Friend A Interests:", friend_a)
print("Friend B Interests:", friend_b)


common_interests = friend_a & friend_b
print("\nCommon Interests (Intersection):", common_interests)


all_interests = friend_a | friend_b
print("All Interests (Union):", all_interests)


unique_to_a = friend_a - friend_b
print("Unique Interests of Friend A (Difference):", unique_to_a)