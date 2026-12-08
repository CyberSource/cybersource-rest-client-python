# Ptsv2paymentsidrefundsProcessingInformationRefundOptions

## Properties
Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reason** | **str** | The reason for the refund. | [optional] 
**reconciliation_id_alternate** | **str** | Alternative reference number that can be up to 12 characters in length. If this field is used, it overrides any data added to the ccCaptureService_reconciliationID field. You can use this value to reconcile Cybersource reports with processor reports. | [optional] 
**skip_fast_refund** | **bool** | Indicates whether to skip fast refund processing for this refund request.  Applicable to follow-on refunds for merchants in India that use VPC processors.  Possible values: - &#x60;true&#x60;: Process the refund as a standard batch file refund. - &#x60;false&#x60;: Process the refund as a fast refund.  | [optional] 

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


