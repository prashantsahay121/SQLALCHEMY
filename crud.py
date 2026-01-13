from db import SessionLocal
from models import Users,Artist,Album

# -------- Single Insert --------
def insert_user(name, email, password):
    session = SessionLocal()
    try:
        user = Users(name=name, email=email, password=password)
        session.add(user)
        session.commit()
        session.refresh(user)
        return user
    except Exception as e:
        session.rollback()
        return e
    finally:
        session.close()


# -------- Multiple Insert --------
def insert_many_users(user_list):
    session = SessionLocal()
    try:
        users = [Users(**u) for u in user_list]
        session.add_all(users)
        session.commit()
        return "Multiple users inserted"
    except Exception as e:
        session.rollback()
        return e
    finally:
        session.close()

# ---------- FETCH ALL ----------
def get_all_users():
    session = SessionLocal()
    try:
        return session.query(Users).all()
    finally:
        session.close()


# ---------- FETCH BY EMAIL ----------
def get_user_by_email(email):
    session = SessionLocal()
    try:
        return session.query(Users).filter(Users.email == email).first()
    finally:
        session.close()


# ---------- UPDATE ----------
def update_user_email(user_id, new_email):
    session = SessionLocal()
    try:
        user = session.query(Users).filter(Users.id == user_id).first()
        if user:
            user.email = new_email
            session.commit()
            return "Updated"
        return "User not found"
    except:
        session.rollback()
        return "Error"
    finally:
        session.close()


# ---------- DELETE ----------
def delete_user(user_id):
    session = SessionLocal()
    try:
        user = session.query(Users).filter(Users.id == user_id).first()
        if user:
            session.delete(user)
            session.commit()
            return "Deleted"
        return "User not found"
    except:
        session.rollback()
        return "Error"
    finally:
        session.close()


def insert_artist(name, country):
    session = SessionLocal()

    try:
        artist = session.query(Artist).filter_by(name=name).first()

        if not artist:
            artist = Artist(name=name, country=country)
            session.add(artist)
            session.commit()
            print(f"{name} inserted")
        else:
            print(f"{name} already exists")

        return artist

    except Exception as e:
        session.rollback()
        print("Error:", e)

    finally:
        session.close()

def insert_album(title, release_year, artist_id):
    session = SessionLocal()

    try:
        album = session.query(Album).filter_by(
            title=title,
            artist_id=artist_id
        ).first()

        if not album:
            album = Album(
                title=title,
                release_year=release_year,
                artist_id=artist_id
            )
            session.add(album)
            session.commit()
            print(f"{title} inserted")
        else:
            print(f"{title} already exists")

        return album

    except Exception as e:
        session.rollback()
        print("Error:", e)

    finally:
        session.close()


# def get_all_albums_with_artist():
#     session = SessionLocal()
#     try:
#         albums = session.query(Album).all()

#         for a in albums:
#             print(a.title, a.artist.name)

#     finally:
#         session.close()

def get_all_albums_with_artist():
    session = SessionLocal()
    try:
        albums = session.query(Album).all()
        return [(a.title, a.artist.name) for a in albums]
    finally:
        session.close()

