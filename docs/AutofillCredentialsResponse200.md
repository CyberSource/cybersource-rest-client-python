# AutofillCredentialsResponse200

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_correlation_id** | **str** | Client Correlation Id used during the tokenization or during FIDO assertion. | 
**instruction_id** | **str** | Transaction identifier. | [optional] 
**status** | **str** | Status of the request. Always &#x60;COMPLETED&#x60; for the Autofill endpoint. Possible values:   - &#x60;COMPLETED&#x60;  | [optional] 
**signed_payload** | **str** | Signed payload containing the payment credentials. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


