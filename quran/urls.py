
from django.urls import path
from cores import views

urlpatterns = [
    # =================================================================
    # *** Interview Date *** #
    # (List)
    path(
        "interview-date/list/",
        views.InterviewDateList.as_view(),
        name="interview-date-list",
    ),
    # (PK)
    path(
        "interview-date/<int:pk>/",
        views.InterviewDatePK.as_view(),
        name="interview-date-pk",
    ),
    # (Search)
    path(
        'interview-date/search/<str:searchstring>/', 
        views.InterviewDateSearchList.as_view(),
        name="interview-date-search-list",
    ),

    # =================================================================
    # *** Quran Path *** #
    # (List)
    path(
        "quran-path/list/",
        views.QuranPathList.as_view(),
        name="quran-path-list",
    ),
    # (PK)
    path(
        "quran-path/<int:pk>/",
        views.QuranPathPK.as_view(),
        name="quran-path-pk",
    ),
    # (Search)
    path(
        'quran-path/search/<str:searchstring>/', 
        views.QuranPathSearchList.as_view(),
        name="quran-path-search-list",
    ),

    # =================================================================
    # *** Class Room *** #
    # (List)
    path(
        "class-room/list/",
        views.ClassRoomList.as_view(),
        name="class-room-list",
    ),
    # (PK)
    path(
        "class-room/<int:pk>/",
        views.ClassRoomPK.as_view(),
        name="class-room-pk",
    ),
    # (Search)
    path(
        'class-room/search/<str:searchstring>/', 
        views.ClassRoomSearchList.as_view(),
        name="class-room-search-list",
    ),

    # =================================================================
    # *** Review Level *** #
    # (List)
    path(
        "review-level/list/",
        views.ReviewLevelList.as_view(),
        name="review-level-list",
    ),
    # (PK)
    path(
        "review-level/<int:pk>/",
        views.ReviewLevelPK.as_view(),
        name="review-level-pk",
    ),
    # (Search)
    path(
        'review-level/search/<str:searchstring>/', 
        views.ReviewLevelSearchList.as_view(),
        name="review-level-search-list",
    ),

    # =================================================================
    # *** Chapter In Quran *** #
    # (List)
    path(
        "chapter-in-quran/list/",
        views.ChapterInQuranList.as_view(),
        name="chapter-in-quran-list",
    ),
    # (PK)
    path(
        "chapter-in-quran/<int:pk>/",
        views.ChapterInQuranPK.as_view(),
        name="chapter-in-quran-pk",
    ),
    # (Search)
    path(
        'chapter-in-quran/search/<str:searchstring>/', 
        views.ChapterInQuranSearchList.as_view(),
        name="chapter-in-quran-search-list",
    ),

    # =================================================================
    # *** Quran Circle *** #
    # (List)
    path(
        "quran-circle/list/",
        views.QuranCircleList.as_view(),
        name="quran-circle-list",
    ),
    # (PK)
    path(
        "quran-circle/<int:pk>/",
        views.QuranCirclePK.as_view(),
        name="quran-circle-pk",
    ),
    # (Search)
    path(
        'quran-circle/search/<str:searchstring>/', 
        views.QuranCircleSearchList.as_view(),
        name="quran-circle-search-list",
    ),

    # =================================================================
    # *** Degree Quran Circle *** #
    # (List)
    path(
        "degree-quran-circle/list/",
        views.DegreeQuranCircleList.as_view(),
        name="degree-quran-circle-list",
    ),
    # (PK)
    path(
        "degree-quran-circle/<int:pk>/",
        views.DegreeQuranCirclePK.as_view(),
        name="degree-quran-circle-pk",
    ),
    # (Search)
    path(
        'degree-quran-circle/search/<str:searchstring>/', 
        views.DegreeQuranCircleSearchList.as_view(),
        name="degree-quran-circle-search-list",
    ),

    # =================================================================
    # *** Live Quran Circle *** #
    # (List)
    path(
        "live-quran-circle/list/",
        views.LiveQuranCircleList.as_view(),
        name="live-quran-circle-list",
    ),
    # (PK)
    path(
        "live-quran-circle/<int:pk>/",
        views.LiveQuranCirclePK.as_view(),
        name="live-quran-circle-pk",
    ),
    # (Search)
    path(
        'live-quran-circle/search/<str:searchstring>/', 
        views.LiveQuranCircleSearchList.as_view(),
        name="live-quran-circle-search-list",
    ),
]
