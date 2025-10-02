#There are five trees in Jack's front yard. He checks each tree to find out how tall it is in inches and writes the height on a sheet of paper. 
#J3ack's list: 98, 94, 41, 96, and 11. What is the average height of a tree in Jack's front yard?

height_of_tree1=float(input("Please enter the height of the first tree :"))
height_of_tree2=float(input("Please enter the height of the second tree :"))
height_of_tree3=float(input("Please enter the height of the third tree :"))
height_of_tree4=float(input("Please enter the height of the fourth tree :"))
height_of_tree5=float(input("Please enter the height of the fifth tree :"))

average_height = (height_of_tree1 + height_of_tree2 + height_of_tree3 + height_of_tree4 + height_of_tree5) / 5
print("The average height of all trees is" ,average_height,"meters.")