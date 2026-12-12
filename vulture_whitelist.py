"""References outside src. See reports/analysis.md for each group."""

from javaobj import JavaClass, JavaObject
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client
from ru.hse.OperationResponse import OperationResponse

# Public client entry points and predefined protocol responses.
Client.get_account_manager
ApiClient.ping
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ENCODING_ERROR_RESPONSE

# Fields read by javaobj's external marshaller.
JavaClass().name
JavaClass().serialVersionUID
JavaClass().flags
JavaClass().superclass
JavaClass().fields_names
JavaClass().fields_types
JavaObject().classdesc
