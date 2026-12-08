# IccAmountDetail

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_amount** | **str** | (Required) The final amount that the customer needs to pay or paid. | 
**currency** | **str** | (Conditional) ISO 4217 currency code. Currency in which the transactionAmount, subTotal, tax, Shipping&amp; handling or discount amount is expressed. Conditionality - Required when either transactionAmount, subTotal, tax, Shipping&amp; handling or discount amount is present.  | 
**sub_total_amount** | **str** | (Optional) The total transaction amount before any taxes or discounts are applied. | [optional] 
**discount_amount** | **str** | (Optional) The total discount amount applied to the transaction. | [optional] 
**shipping_amount** | **str** | (Optional) The total shipping and handling cost(amount) applied to the transaction. | [optional] 
**handling_amount** | **str** | (Optional) The total shipping and handling cost(amount) applied to the transaction. | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


