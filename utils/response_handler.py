from rest_framework.response import Response

def response_list(params):
    data = params.get('data', None)
    message = params.get('message', 'Successfull to fetch api.')
    status = params.get('status', 500)
    status_text = params.get('status_text', 'Successfull.')
    pagination = params.get('pagination', {})

    if ( status >= 400 ):
        return response_errors({
            'status': status,
            'errors': params.get('errors'),
            'message': message,
        })
    else:
        response_data = {
            'data': data,
            'message': message,
            'status': status,
            'status_text': status_text,
            'pagination': {
                'page': pagination.get('page', 1),
                'size': pagination.get('size', 3),
                'order_fields': pagination.get('order_fields', []),
                'order_by': pagination.get('order_by', 'asc'),
                'query': pagination.get('query', ''),
            }
        }

    return Response(response_data, status=status)


def response_data(params): 
    data = params.get('data', None)
    message = params.get('message', 'Successfull to fetch api.')
    status = params.get('status', 500)
    status_text = params.get('status_text', 'Successfull.') 

    print(params.get("errors"))
    if ( status >= 400 ):
        return response_errors({
            'status': status,
            'errors': params.get('errors'),
            'message': message,
        })
    else:
        response_data = {
            'data': data,
            'message': message,
            'status': status,
            'status_text': status_text,
        }
        
    return Response(response_data, status=status)

def response_errors(params):
    message = params.get('message', 'Failed to fetch api.')
    status = params.get('status', 500)
    status_text = params.get('status_text', 'Failed.')

    response_data = {
        'data': None,
        'message': message,
        'status': status,
        'status_text': status_text,
        'errors': params.get('errors')
    }

    return Response(response_data, status=status)