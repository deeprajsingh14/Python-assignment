# Used dictionary and basic operations. Using if else:
# 3.Write to a File
# Write a program to create a text file and write some content to it.

data = {
    "Deepraj" : "Boy",
    "Rich" : "Girl"
}
file_name = ("fileResult.py")

if len(data) > 0:
    file = open(file_name,"w")
    for key,value in data.items():
        file.write (value + "\n")

    file.close()
    print("Data written to file successfully.")

else:
    print("No data available.")        