# AgenticCardEnrollmentRequest

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_correlation_id** | **str** | (Required) Client Correlation Id used during the tokenization or during FIDO assertion. You may reuse a value, but if you do, use the same value consistently across all associated ICC calls. | 
**device_information** | [**Iccv1tokensEnrollDeviceInformation**](Iccv1tokensEnrollDeviceInformation.md) |  | 
**buyer_information** | [**Iccv1tokensBuyerInformation**](Iccv1tokensBuyerInformation.md) |  | 
**bill_to** | [**Iccv1tokensBillTo**](Iccv1tokensBillTo.md) |  | 
**consumer_identity** | [**Iccv1tokensConsumerIdentity**](Iccv1tokensConsumerIdentity.md) |  | 
**payment_information** | [**Iccv1tokensEnrollPaymentInformation**](Iccv1tokensEnrollPaymentInformation.md) |  | 
**enrollment_reference_data** | [**Iccv1tokensEnrollmentReferenceData**](Iccv1tokensEnrollmentReferenceData.md) |  | 
**assurance_data** | [**list[Iccv1tokensAssuranceData]**](Iccv1tokensAssuranceData.md) | (Optional) Assurance data. | [optional] 
**consent_data** | [**list[Iccv1tokensConsentData]**](Iccv1tokensConsentData.md) | (Optional) Consent data. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


