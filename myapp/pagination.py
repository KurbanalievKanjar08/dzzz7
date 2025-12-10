from rest_framework.pagination import PageNumberPagination

class CommentPagination(PageNumberPagination):
    page_size = 6 # Бир барактагы комментарийлердин саны
    page_size_query_param = 'page_size' # Мисалы: /comments/?page_size=10
    max_page_size = 100