# Iccv1instructionsinstructionIdconfirmationsOrderInformation

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**order_id** | **str** | (Optional) Unique identifier for the order. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**order_status** | **str** | (Optional) Status of the order. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**order_date** | **str** | (Optional) Order date (UTC time in Epoch format). Ignored for purchase intents created with Credentials for instruction. | [optional] 
**expected_delivery_date** | **str** | (Optional) Expected delivery date for the order (UTC time in Epoch format). Ignored for purchase intents created with Credentials for instruction. | [optional] 
**amount_detail** | [**IccAmountDetail**](IccAmountDetail.md) |  | 
**ship_to** | [**Iccv1instructionsinstructionIdcredentialsOrderInformationShipTo**](Iccv1instructionsinstructionIdcredentialsOrderInformationShipTo.md) |  | [optional] 
**shipping_details** | [**IccShippingDetails**](IccShippingDetails.md) |  | [optional] 
**tracking_id** | **str** | (Optional) Tracking ID for the shipment. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**carrier** | **str** | (Optional) Shipping carrier or provider. Ignored for purchase intents created with Credentials for instruction. | [optional] 
**line_items** | [**list[Iccv1instructionsinstructionIdcredentialsOrderInformationLineItems]**](Iccv1instructionsinstructionIdcredentialsOrderInformationLineItems.md) | (Optional) Ignored for purchase intents created with Credentials for instruction. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


