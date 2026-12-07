# Iccv1instructionsinstructionIdconfirmationsConfirmationData

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**client_reference_information** | [**Iccv1instructionsinstructionIdcredentialsClientReferenceInformation**](Iccv1instructionsinstructionIdcredentialsClientReferenceInformation.md) |  | 
**mandate_reference_data** | [**list[Iccv1instructionsinstructionIdconfirmationsMandateReferenceData]**](Iccv1instructionsinstructionIdconfirmationsMandateReferenceData.md) | (Conditional) Required with exactly one entry for purchase intents created with Credentials for instruction; optional for other purchase intents.  | [optional] 
**encrypted_purchase_data** | **str** | (Optional) For purchase intents created with Credentials for instruction only. Order and shipping data in JWE form; decrypted only in the event of a dispute. Optional even for the VIC V2 bundle API, where the instruction was created by /icc/v1/credentials-for-instruction; send it when you want the order and shipping details kept on record for dispute resolution. | [optional] 
**order_information** | [**Iccv1instructionsinstructionIdconfirmationsOrderInformation**](Iccv1instructionsinstructionIdconfirmationsOrderInformation.md) |  | [optional] 
**merchant_information** | [**Iccv1instructionsinstructionIdconfirmationsMerchantInformation**](Iccv1instructionsinstructionIdconfirmationsMerchantInformation.md) |  | [optional] 
**processor_information** | [**Iccv1instructionsinstructionIdconfirmationsProcessorInformation**](Iccv1instructionsinstructionIdconfirmationsProcessorInformation.md) |  | 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


