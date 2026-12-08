# AutofillCredentialsRequest

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_correlation_id** | **str** | (Required) Client Correlation Id used during the tokenization or during FIDO assertion. You may reuse a value, but if you do, use the same value consistently across all associated ICC calls. | 
**agent_id** | **str** | (Optional) Visa agent identifier, the agent&#39;s 11-digit Token Requestor ID. When omitted, the Token Requestor ID configured for your client is used. If you are using an open-source agent (OSA), set agentId to 11111111111. | [optional] 
**payment_information** | [**Iccv1tokensPaymentInformation**](Iccv1tokensPaymentInformation.md) |  | [optional] 
**device_information** | [**Iccv1tokensDeviceInformation**](Iccv1tokensDeviceInformation.md) |  | 
**buyer_information** | [**Iccv1tokensBuyerInformation**](Iccv1tokensBuyerInformation.md) |  | [optional] 
**consumer** | [**Iccv1autofillConsumer**](Iccv1autofillConsumer.md) |  | [optional] 
**tokenized_card** | [**IccTokenizedCard**](IccTokenizedCard.md) |  | [optional] 
**assurance_data** | [**list[Iccv1tokensAssuranceData]**](Iccv1tokensAssuranceData.md) | (Required) Assurance data. | 
**transaction_data** | [**Iccv1autofillTransactionData**](Iccv1autofillTransactionData.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


