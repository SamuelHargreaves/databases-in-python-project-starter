from lib.album import Album

def test_albums_constructs():
    album = Album(1, "Test Title", 2000, 2)
    assert album.id == 1
    assert album.title == "Test Title"
    assert album.release_year == 2000
    assert album.artist_id == 2

"""
We can format artists to strings nicely
"""
def test_albums_format_nicely():
    album = Album(1, "Test Title", 2000, 2)
    assert str(album) == "Album(1, Test Title, 2000, 2)"
    # Try commenting out the `__repr__` method in lib/artist.py
    # And see what happens when you run this test again.

"""
We can compare two identical artists
And have them be equal
"""
def test_albums_are_equal():
    album1 = Album(1, "Test Title", 2000, 2)
    album2 = Album(1, "Test Title", 2000, 2)
    assert album1 == album2