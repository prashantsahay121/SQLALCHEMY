from crud import insert_user, insert_many_users,insert_artist,insert_album,get_all_users, get_user_by_email,get_all_albums_with_artist

# ---- Single Insert ----
insert_user("Aman", "aman@gmail.com", "123")
insert_user("Neha", "neha@gmail.com", "456")

# ---- Multiple Insert ----
insert_many_users([
    {"name":"Ravi","email":"ravi@gmail.com","password":"111"},
    {"name":"Pooja","email":"pooja@gmail.com","password":"222"}
])

print("Data inserted")

insert_user("Aman", "aman@gmail.com", "123")

insert_artist("Arijit Singh", "India")
insert_artist("Taylor Swift", "USA")
insert_artist("Arijit Singh", "India")




insert_album("Ashiqui 2", 2013, 1)
insert_album("1989", 2014, 2)
insert_album("Ashiqui 2", 2013, 1)

users = get_all_users()

for u in users:
    print(u.id, u.name, u.email)


user = get_user_by_email("prashant@gmail.com")

if user:
    print(user.id, user.name, user.email)
else:
    print("User not found")


# get_all_albums_with_artist()
data = get_all_albums_with_artist()
print(data)

