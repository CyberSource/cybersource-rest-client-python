# CyberSource.UnifiedApi

All URIs are relative to *https://apitest.cybersource.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**autofill_transaction**](UnifiedApi.md#autofill_transaction) | **POST** /icc/v1/autofill | Autofill transaction
[**credentials_for_instruction**](UnifiedApi.md#credentials_for_instruction) | **POST** /icc/v1/credentials-for-instruction | Credentials for instruction


# **autofill_transaction**
> AutofillCredentialsResponse200 autofill_transaction(autofill_credentials_request)

Autofill transaction

Execute an autofill transaction that combines purchase-intent creation and payment-credential retrieval for an already-enrolled consumer. Use this endpoint instead of chaining Initiate a purchase intent and Retrieve payment credentials when the consumer's card is already enrolled — identify the consumer via buyerInformation.merchantCustomerId, or optionally pass consumer for inline enrollment if the referenced token is not yet enrolled. Provide a payment reference (paymentInformation), device information, assurance data, and transaction data for the merchant/order. Always returns COMPLETED (HTTP 200) with a signed payload; unlike the other Intelligent Commerce operations, this endpoint does not have a PENDING/202 branch.

### Example 
```python
from __future__ import print_function
import time
import CyberSource
from CyberSource.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = CyberSource.UnifiedApi()
autofill_credentials_request = CyberSource.AutofillCredentialsRequest() # AutofillCredentialsRequest | 

try: 
    # Autofill transaction
    api_response = api_instance.autofill_transaction(autofill_credentials_request)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UnifiedApi->autofill_transaction: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **autofill_credentials_request** | [**AutofillCredentialsRequest**](AutofillCredentialsRequest.md)|  | 

### Return type

[**AutofillCredentialsResponse200**](AutofillCredentialsResponse200.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json;charset=utf-8
 - **Accept**: application/hal+json;charset=utf-8

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **credentials_for_instruction**
> CredentialsForInstructionResponse200 credentials_for_instruction(agentic_credentials_for_instruction_request)

Credentials for instruction

Execute a single call that enrolls the consumer and card if needed, creates a purchase intent, and returns payment credentials. Always returns HTTP 200 with status COMPLETED on success; there is no PENDING/202 branch for this endpoint. The instructionId returned is used for Cancel a purchase intent, Retrieve payment credentials, and Confirm transaction events, which each note the rules that apply specifically to purchase intents created with Credentials for instruction. Exactly one transactionData entry and exactly one mandateReferenceData entry are accepted. paymentInformation.transientToken is not accepted on this endpoint.

### Example 
```python
from __future__ import print_function
import time
import CyberSource
from CyberSource.rest import ApiException
from pprint import pprint

# create an instance of the API class
api_instance = CyberSource.UnifiedApi()
agentic_credentials_for_instruction_request = CyberSource.AgenticCredentialsForInstructionRequest() # AgenticCredentialsForInstructionRequest | 

try: 
    # Credentials for instruction
    api_response = api_instance.credentials_for_instruction(agentic_credentials_for_instruction_request)
    pprint(api_response)
except ApiException as e:
    print("Exception when calling UnifiedApi->credentials_for_instruction: %s\n" % e)
```

### Parameters

Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **agentic_credentials_for_instruction_request** | [**AgenticCredentialsForInstructionRequest**](AgenticCredentialsForInstructionRequest.md)|  | 

### Return type

[**CredentialsForInstructionResponse200**](CredentialsForInstructionResponse200.md)

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: application/json;charset=utf-8
 - **Accept**: application/hal+json;charset=utf-8

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

