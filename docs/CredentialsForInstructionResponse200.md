# CredentialsForInstructionResponse200

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_correlation_id** | **str** | Client Correlation Id used during the tokenization or during FIDO assertion. | 
**instruction_id** | **str** | Unique instruction identifier. | 
**status** | **str** | Status of the request. Always COMPLETED for this endpoint.   Possible values:   - &#x60;COMPLETED&#x60;  | [optional] 
**signed_payload** | **str** | Signed payload containing the payment credentials. A JWS-signed payload, or an encrypted-and-signed JWE when the merchant has an encryption key configured and encryptionOverride was not set to true. | [optional] 
**network** | **str** | Card network of the credential. | [optional] 
**pan_last_four** | **str** | Last four digits of the card number. | [optional] 
**pan_expiration_month** | **str** | Card expiration month, 2 digits. | [optional] 
**pan_expiration_year** | **str** | Card expiration year, 4 digits. | [optional] 
**payment_account_reference** | **str** | Payment Account Reference, returned when available. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


