# Iccv1instructionsinstructionIdcredentialsTransactionData

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_reference_information** | [**Iccv1instructionsinstructionIdcredentialsClientReferenceInformation**](Iccv1instructionsinstructionIdcredentialsClientReferenceInformation.md) |  | 
**mandate_reference_data** | [**list[Iccv1instructionsinstructionIdcredentialsMandateReferenceData]**](Iccv1instructionsinstructionIdcredentialsMandateReferenceData.md) | (Conditional) Mandate Reference Data.   Required with exactly one entry for purchase intents created with Credentials for instruction; optional for other purchase intents.  | [optional] 
**type** | **str** | (Conditional) Type of the transaction. This field is used to determine the type of transaction and the associated processing rules.   Possible values:     - &#x60;PURCHASE&#x60; (Default)   - &#x60;BILL_PAYMENT&#x60;   - &#x60;MONEY_TRANSFER&#x60;   - &#x60;DISBURSEMENT&#x60;   - &#x60;P2P&#x60;    Ignored for purchase intents created with Credentials for instruction.  | [optional] 
**order_information** | [**Iccv1instructionsinstructionIdcredentialsOrderInformation**](Iccv1instructionsinstructionIdcredentialsOrderInformation.md) |  | 
**payment_service_provider_url** | **str** | (Conditional) URL of the payment service provider. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**payment_service_provider_name** | **str** | (Conditional) Name of the payment service provider. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**merchant_order_id** | **str** | (Conditional) Digital Payment Application generated order/invoice number corresponding to a Consumer purchase. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**merchant_information** | [**Iccv1instructionsinstructionIdcredentialsMerchantInformation**](Iccv1instructionsinstructionIdcredentialsMerchantInformation.md) |  | 
**payment_options** | [**Iccv1instructionsinstructionIdcredentialsPaymentOptions**](Iccv1instructionsinstructionIdcredentialsPaymentOptions.md) |  | [optional] 
**attachments** | [**list[Iccv1instructionsinstructionIdcredentialsAttachments]**](Iccv1instructionsinstructionIdcredentialsAttachments.md) | (Optional) Ignored for purchase intents created with Credentials for instruction. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


