# Iccv1instructionsinstructionIdcredentialsOrderInformation

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**amount_detail** | [**IccAmountDetail**](IccAmountDetail.md) |  | 
**ship_to** | [**Iccv1instructionsinstructionIdcredentialsOrderInformationShipTo**](Iccv1instructionsinstructionIdcredentialsOrderInformationShipTo.md) |  | [optional] 
**line_items** | [**list[Iccv1instructionsinstructionIdcredentialsTransactionDataOrderInformationLineItems]**](Iccv1instructionsinstructionIdcredentialsTransactionDataOrderInformationLineItems.md) | (Optional) Ignored for purchase intents created with Credentials for instruction. | [optional] 
**delivery_method** | **str** | (Conditional) An indication of the manner in which the purchased goods are to be delivered   Possible values:     - &#x60;NO_DELIVERY&#x60;   - &#x60;ADDRESS_BILLING&#x60;   - &#x60;ADDRESS_ON_FILE&#x60;   - &#x60;ADDRESS_OTHER&#x60;   - &#x60;PICKUP&#x60;   - &#x60;ELECTRONIC&#x60;  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


