# AgenticCancelPurchaseIntentRequest

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_correlation_id** | **str** | (Required) Client Correlation Id used during the tokenization or during FIDO assertion. You may reuse a value, but if you do, use the same value consistently across all associated ICC calls. | 
**payment_information** | [**Iccv1tokensPaymentInformation**](Iccv1tokensPaymentInformation.md) |  | 
**device_information** | [**Iccv1tokensDeviceInformation**](Iccv1tokensDeviceInformation.md) |  | 
**assurance_data** | [**list[Iccv1tokensAssuranceData]**](Iccv1tokensAssuranceData.md) | (Required) Assurance data.   Not used for purchase intents created with Credentials for instruction, though it is still required; populate it the same way you would for other purchase intents.  | 
**agent** | [**Iccv1credentialsforinstructionAgent**](Iccv1credentialsforinstructionAgent.md) |  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


