# Gerado por scripts/generate_types.py a partir de openapi/openapi-public.json. Não edite à mão.
# ruff: noqa
from __future__ import annotations

from typing import Any, Optional, TypedDict, Union

__all__ = [
    'AbConfigRequest',
    'AbResultsResponse',
    'AbuseContainmentState',
    'AbuseFindingItem',
    'AbuseHistorySummary',
    'AddMembersRequest',
    'AddMembersResponse',
    'AddOrganizationNoteRequest',
    'AdminBillingReconciliationOrganization',
    'AdminBillingReconciliationResponse',
    'AdminBillingUsage',
    'AdminCampaignAbuseFinding',
    'AdminCampaignApprovalCategory',
    'AdminCampaignApprovalOrganization',
    'AdminCampaignApprovalQueueItem',
    'AdminCampaignApprovalTemplate',
    'AdminCandidateOrganization',
    'AdminCategoryConsentEvidence',
    'AdminDeliveryBlockSummary',
    'AdminDeliveryDetailResponse',
    'AdminDeliveryEvent',
    'AdminDeliveryPartition',
    'AdminDeliveryResendLink',
    'AdminDeliverySummary',
    'AdminDeliveryWebhookAttempt',
    'AdminDlqCauseCounts',
    'AdminDlqEmailSendItem',
    'AdminFailedImportItem',
    'AdminFeatureInterestCount',
    'AdminFeatureInterestResponse',
    'AdminFeatureInterestSummaryResponse',
    'AdminHomeCounterResponse',
    'AdminHomeResponse',
    'AdminHomeSesResponse',
    'AdminHomeThresholdsResponse',
    'AdminLeadResponse',
    'AdminOrganizationApiKey',
    'AdminOrganizationCampaign',
    'AdminOrganizationDetailResponse',
    'AdminOrganizationDomain',
    'AdminOrganizationMember',
    'AdminOrganizationOverage',
    'AdminOrganizationOverrideSummary',
    'AdminOrganizationPlan',
    'AdminOrganizationReputation',
    'AdminOrganizationReputationTier',
    'AdminOrganizationSummary',
    'AdminOrganizationUsage',
    'AdminOrganizationWebhook',
    'AdminOrganizationWebhookAttempt',
    'AdminQuotaEvidence',
    'AdminRedispatchCampaignRequest',
    'AdminRemoveSuppressionRequest',
    'AdminReprocessImportRequest',
    'AdminSearchResult',
    'AdminSendDiagnosticsResponse',
    'AdminSenderDomainDetailResponse',
    'AdminSenderDomainEvidence',
    'AdminSenderDomainItem',
    'AdminStuckCampaignItem',
    'AdminSuppressionEvidence',
    'AdminSuppressionItem',
    'AdminTrialDomainHistoryItem',
    'AdminWebhookDeadLetterItem',
    'AdminWebhookDeadLetterReplayRequest',
    'AdminWebhookDeadLetterReplayResponse',
    'AdminWebhookDeadLetterSkip',
    'AdminWebhookHealthItem',
    'AllowedTestRecipientResponse',
    'ArchiveTemplateRequest',
    'AuthorizeWhatsAppTestRecipientRequest',
    'BackfillCustomersRequest',
    'BillingBackfillRequest',
    'CampaignApprovalResponse',
    'CampaignAttributeResponse',
    'CampaignAudienceResponse',
    'CampaignBudgetPacingResponse',
    'CampaignChannelRequest',
    'CampaignChannelResponse',
    'CampaignChannelStatsResponse',
    'CampaignCoverageResponse',
    'CampaignFailureStatsResponse',
    'CampaignListItem',
    'CampaignPreflightBlocker',
    'CampaignPreflightResponse',
    'CampaignRecipientChannelItem',
    'CampaignRecipientItem',
    'CampaignResponse',
    'CampaignReviewRequest',
    'CampaignStatsResponse',
    'CampaignVariableBlockerDetail',
    'CampaignVariableResponse',
    'CampaignVariablesResponse',
    'ChangeOrganizationPlanRequest',
    'ChangeRoleRequest',
    'ChannelPreflightResponse',
    'CompleteWhatsAppSetupRequest',
    'ContactAttributeListResponse',
    'ContactAttributeResponse',
    'ContactListMemberItem',
    'ContactListResponse',
    'ControllerSubjectControllerRef',
    'ControllerSubjectConversionRecord',
    'ControllerSubjectExportResponse',
    'ControllerSubjectInvitationRecord',
    'ControllerSubjectLeadRecord',
    'ControllerSubjectLeadSection',
    'ControllerSubjectLookupRequest',
    'ControllerSubjectMembershipRecord',
    'ControllerSubjectOperatorRecord',
    'ControllerSubjectProcessorSection',
    'ControllerSubjectScopeResult',
    'ConvertLeadRequest',
    'ConvertLeadResponse',
    'CountSegmentResponse',
    'CreateApiKeyRequest',
    'CreateCampaignRequest',
    'CreateCheckoutSessionRequest',
    'CreateContactListRequest',
    'CreateCustomerWebhookRequest',
    'CreateCustomerWebhookResponse',
    'CreateDataSubjectRequest',
    'CreateNotificationCategoryRequest',
    'CreateNotificationTypeRequest',
    'CreateNotificationTypeResponse',
    'CreatePortalSessionRequest',
    'CreateSegmentRequest',
    'CreateSenderDomainRequest',
    'CreateSenderIdentityRequest',
    'CreateSuppressionRequest',
    'CreateTemplateRequest',
    'CreateVariantRequest',
    'CreateWhatsAppNumberProvisioningRequest',
    'CreateWhatsAppProviderMigrationRequest',
    'CreateWhatsAppTemplateRequest',
    'CursorPageOfAbuseFindingItem',
    'CursorPageOfAdminCampaignApprovalQueueItem',
    'CursorPageOfAdminDeliverySummary',
    'CursorPageOfAdminFailedImportItem',
    'CursorPageOfAdminFeatureInterestResponse',
    'CursorPageOfAdminLeadResponse',
    'CursorPageOfAdminOrganizationSummary',
    'CursorPageOfAdminSearchResult',
    'CursorPageOfAdminSenderDomainItem',
    'CursorPageOfAdminStuckCampaignItem',
    'CursorPageOfAdminSuppressionItem',
    'CursorPageOfAdminTrialDomainHistoryItem',
    'CursorPageOfCampaignListItem',
    'CursorPageOfCampaignRecipientItem',
    'CursorPageOfContactListMemberItem',
    'CursorPageOfContactListResponse',
    'CursorPageOfCustomerWebhookResponse',
    'CursorPageOfDeliveryListItem',
    'CursorPageOfImportJobResponse',
    'CursorPageOfMediaAssetListItem',
    'CursorPageOfNotificationCategoryResponse',
    'CursorPageOfNotificationTypeListItem',
    'CursorPageOfOrganizationNoteItem',
    'CursorPageOfRecipientListItem',
    'CursorPageOfSenderDomainListItem',
    'CursorPageOfSenderIdentityResponse',
    'CursorPageOfSuppressionResponse',
    'CursorPageOfTemplateListItem',
    'CursorPageOfTemplateVersionResponse',
    'CursorPageOfWebhookAttemptResponse',
    'CustomerWebhookResponse',
    'DashboardMaintenanceRequest',
    'DeleteOrganizationNoteRequest',
    'DeleteOrganizationRequest',
    'DeleteTemplateRequest',
    'DeletionPreflightBlockerDto',
    'DeletionPreflightNotificationTypeRefDto',
    'DeletionPreflightResponse',
    'DeliveryDetailResponse',
    'DeliveryEventResponse',
    'DeliveryFailureResponse',
    'DeliveryFromResponse',
    'DeliveryListItem',
    'DeliveryNotificationTypeDetailResponse',
    'DeliveryNotificationTypeListResponse',
    'DeliveryRecipientResponse',
    'DeliveryTemplateResponse',
    'DiffChangesResponse',
    'DiffTemplateVersionResponse',
    'DkimStatusResponse',
    'DlqReplayRequest',
    'DnsCheckBlockResponse',
    'DnsRecordResponse',
    'EraseControllerSubjectRequest',
    'EraseControllerSubjectResponse',
    'EraseRecipientResponse',
    'ExpireOrganizationOverrideRequest',
    'ExtendOrganizationTrialRequest',
    'ExtractBrandRequest',
    'ExtractBrandResponse',
    'FounderOfferResponse',
    'GenerateTemplateFromPrintForm',
    'GenerateTemplateRequest',
    'GenerateTemplateResponse',
    'GetCustomerWebhookResponse',
    'GetNotificationTypeBySlugResponse',
    'GrantAdminOperatorRequest',
    'GrantSectorApprovalRequest',
    'ImportActorRef',
    'ImportExternalMediaRequest',
    'ImportJobResponse',
    'ImportQuarantineResponse',
    'ImportTemplateRequest',
    'ImportTemplateResponse',
    'ImportTemplateSource',
    'ImportTemplateTemplate',
    'ImportTemplateVersionData',
    'InviteMemberRequest',
    'ListAdminWebhookDeadLettersResponse',
    'ListAdminWebhookHealthResponse',
    'ListDlqEmailSendResponse',
    'ListSegmentsResponse',
    'MakeRecurringRequest',
    'MediaAssetDetailsResponse',
    'MediaAssetListItem',
    'MediaAssetResponse',
    'MediaAssetUsage',
    'MemberInput',
    'NotificationCategoryRef',
    'NotificationCategoryResponse',
    'NotificationTypeChannelRequest',
    'NotificationTypeChannelResponse',
    'NotificationTypeListItem',
    'NotifyLeadsLaunchRequest',
    'NotifyLeadsLaunchResponse',
    'OnboardingRequest',
    'OrganizationAbuseHistoryResponse',
    'OrganizationBriefingRequest',
    'OrganizationContainmentRequest',
    'OrganizationContainmentResponse',
    'OrganizationDoubleOptInResponse',
    'OrganizationNoteItem',
    'OrganizationOverrideRequest',
    'OrganizationReputationTierResponse',
    'OrganizationTimelineEntry',
    'OrganizationTimelineResponse',
    'PickWinnerRequest',
    'PickWinnerResponse',
    'PingRequest',
    'PreservedScope',
    'PreviewCampaignRequest',
    'PreviewCampaignResponse',
    'PreviewSegmentResponse',
    'PreviewTemplateRequest',
    'PreviewTemplateResponse',
    'PreviewVariableResponse',
    'PrintReferenceOptions',
    'PrintReferenceResult',
    'ProblemDetails',
    'PublishTemplateRequest',
    'PublishWhatsAppTemplateRequest',
    'ReactivateOrganizationRequest',
    'RecheckAdminSenderDomainRequest',
    'RecipientContactPointResponse',
    'RecipientDataCampaign',
    'RecipientDataDelivery',
    'RecipientDataDeliveryEvent',
    'RecipientDataEngagement',
    'RecipientDataExportResponse',
    'RecipientDataListMembership',
    'RecipientDataPreference',
    'RecipientDataProfile',
    'RecipientEngagementSummary',
    'RecipientGlobalSuppressionResponse',
    'RecipientListItem',
    'RecipientPreferenceConfirmationResponse',
    'RecipientPreferenceResponse',
    'RecipientPreferencesResponse',
    'RecipientResponse',
    'ReconcileWhatsAppBillingRequest',
    'RefineDocumentRequest',
    'RefineDocumentResponse',
    'RefineMessageDto',
    'RegisterFeatureInterestRequest',
    'RejectCampaignRequest',
    'ReplayFailedResponse',
    'ReputationCounts',
    'ReputationOrganization',
    'ReputationResponse',
    'ReputationTierChangeResponse',
    'ReputationTierProgressResponse',
    'ReputationTierResponse',
    'RequestRecipientVerificationRequest',
    'RequestRecipientVerificationResponse',
    'ResendConsentConfirmationResponse',
    'ResendDeliveryRecipientOverride',
    'ResendDeliveryRequest',
    'ResendDeliveryResponse',
    'RestoreTemplateVersionRequest',
    'RestoreTemplateVersionResponse',
    'RestoreWarning',
    'RevokeAdminOperatorRequest',
    'RevokeSectorApprovalRequest',
    'ScheduleCampaignRequest',
    'SectorApprovalItem',
    'SectorApprovalsResponse',
    'SegmentRecipientItem',
    'SegmentResponse',
    'SendEmailAddressDto',
    'SendEmailRecipientDto',
    'SendEmailRequest',
    'SendEmailResponse',
    'SendEmailTemplateRef',
    'SendPauseResponse',
    'SendWhatsAppMessageRequest',
    'SendWhatsAppRealTestRequest',
    'SendWhatsAppRecipient',
    'SendWhatsAppSandboxMessageRequest',
    'SendWhatsAppTemplate',
    'SenderDomainDetailResponse',
    'SenderDomainListItem',
    'SenderDomainTransferRequest',
    'SenderIdentityQuotaResponse',
    'SenderIdentityResponse',
    'SesApprovalRequest',
    'SesApprovalResponse',
    'SetActiveOrganizationRequest',
    'SetDeveloperModeRequest',
    'SetOrganizationDoubleOptInRequest',
    'SetOrganizationReputationTierRequest',
    'SetReputationTierRiseLockRequest',
    'SetSendPauseRequest',
    'StartWhatsAppSetupRequest',
    'SuppressionResponse',
    'TemplateBlockChange',
    'TemplateDocumentDiff',
    'TemplateExportEnvelope',
    'TemplateExportSource',
    'TemplateExportTemplate',
    'TemplateExportVersionData',
    'TemplateFieldDiff',
    'TemplateListItem',
    'TemplatePropertyChange',
    'TemplateResponse',
    'TemplateTextDiff',
    'TemplateTextSegment',
    'TemplateVariablesDiff',
    'TemplateVersionResponse',
    'TemplateWarning',
    'TemplateWordDiff',
    'TestCampaignRequest',
    'TestEnvironmentBackfillRequest',
    'TestEnvironmentResponse',
    'TestWebhookResponse',
    'TrackingDomainRequest',
    'TrackingDomainResponse',
    'TransferOwnershipRequest',
    'TriageAbuseFindingRequest',
    'TrialDomainReleaseRequest',
    'TriggerDeliveryResult',
    'TriggerNotificationRequest',
    'TriggerNotificationResponse',
    'TriggerRecipientDto',
    'UpdateCampaignRequest',
    'UpdateContactListRequest',
    'UpdateCustomerWebhookRequest',
    'UpdateDataSubjectRequest',
    'UpdateNotificationCategoryRequest',
    'UpdateNotificationTypeRequest',
    'UpdateNotificationTypeResponse',
    'UpdateOrganizationRequest',
    'UpdateProfileRequest',
    'UpdateRecipientGlobalSuppressionRequest',
    'UpdateRecipientGlobalSuppressionResponse',
    'UpdateRecipientPreferenceRequest',
    'UpdateSegmentRequest',
    'UpdateSenderDomainRequest',
    'UpdateSenderIdentityRequest',
    'UpdateTemplateRequest',
    'UpdateVariantRequest',
    'UpdateWhatsAppBusinessProfileRequest',
    'UpdateWhatsAppNumberAddOnRequest',
    'UpdateWhatsAppTemplateRequest',
    'UpsertContactAttributeRequest',
    'ValidateEmailRequest',
    'ValidateEmailResponse',
    'ValidateExternalMediaUrlRequest',
    'ValidateSegmentRequest',
    'ValidateSegmentResponse',
    'VariableBindingRequest',
    'VariableBindingResponse',
    'VariableDeclarationDto',
    'VariantResponse',
    'VariantResultItem',
    'WebhookAttemptResponse',
    'WeeklyQueueMovement',
    'WeeklyReportItem',
    'WeeklyReportListResponse',
    'WhatsAppRealTestCapabilityResponse',
    'WhatsAppTemplateComponentDto',
    'WhatsAppTestCapabilitiesResponse',
    'WhatsAppTestEnvironmentCapabilityResponse',
    'WritingAssistRequest',
    'WritingAssistResponse',
]


# Sempre presente na resposta / obrigatório no pedido: ab_enabled.
AbConfigRequest = TypedDict(
    'AbConfigRequest',
    {
        'ab_enabled': bool,
        'ab_mode': Optional[str],
        'ab_test_percentage': Optional[int],
        'ab_test_window_hours': Optional[int],
        'ab_metric': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: campaign_id, ab_mode, winner_decided, variants.
AbResultsResponse = TypedDict(
    'AbResultsResponse',
    {
        'campaign_id': str,
        'ab_mode': str,
        'ab_metric': Optional[str],
        'winner_decided': bool,
        'winner_variant_id': Optional[str],
        'winner_decided_at': Optional[str],
        'variants': list['VariantResultItem'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: sending_paused, requires_campaign_approval, requires_verified_sender_domain.
AbuseContainmentState = TypedDict(
    'AbuseContainmentState',
    {
        'sending_paused': bool,
        'requires_campaign_approval': bool,
        'requires_verified_sender_domain': bool,
        'max_deliveries_per_hour': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, signal, detail, window_start_at, window_end_at, status, created_at, containment.
AbuseFindingItem = TypedDict(
    'AbuseFindingItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'signal': str,
        'detail': str,
        'window_start_at': str,
        'window_end_at': str,
        'status': str,
        'triaged_by_admin_operator_id': Optional[str],
        'triaged_at': Optional[str],
        'notes': Optional[str],
        'created_at': str,
        'containment': 'AbuseContainmentState',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: total, new, in_review, false_positive, contained, volume_spike, bounce_rate, complaint_rate.
AbuseHistorySummary = TypedDict(
    'AbuseHistorySummary',
    {
        'total': int,
        'new': int,
        'in_review': int,
        'false_positive': int,
        'contained': int,
        'volume_spike': int,
        'bounce_rate': int,
        'complaint_rate': int,
        'first_seen_at': Optional[str],
        'last_seen_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipients.
AddMembersRequest = TypedDict(
    'AddMembersRequest',
    {
        'recipients': list['MemberInput'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: added, skipped.
AddMembersResponse = TypedDict(
    'AddMembersResponse',
    {
        'added': int,
        'skipped': int,
    },
    total=False,
)


AddOrganizationNoteRequest = TypedDict(
    'AddOrganizationNoteRequest',
    {
        'body': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, organization_name, plan_code, plan_name, billing_cycle, stripe_customer_present, stripe_subscription_present, usage, issues.
AdminBillingReconciliationOrganization = TypedDict(
    'AdminBillingReconciliationOrganization',
    {
        'organization_id': str,
        'organization_name': str,
        'plan_code': str,
        'plan_name': str,
        'billing_cycle': str,
        'stripe_customer_present': bool,
        'stripe_subscription_present': bool,
        'plan_paid_until': Optional[str],
        'usage': 'AdminBillingUsage',
        'issues': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: day, data, has_more.
AdminBillingReconciliationResponse = TypedDict(
    'AdminBillingReconciliationResponse',
    {
        'day': str,
        'data': list['AdminBillingReconciliationOrganization'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: delivery_count, transactional_count, marketing_count, day_delivery_count, day_transactional_count, included_deliveries, included_with_tolerance, overage_quantity, cumulative_overage_quantity, estimated_brl_cents, overage_status.
AdminBillingUsage = TypedDict(
    'AdminBillingUsage',
    {
        'delivery_count': int,
        'transactional_count': int,
        'marketing_count': int,
        'day_delivery_count': int,
        'day_transactional_count': int,
        'included_deliveries': int,
        'included_with_tolerance': int,
        'overage_quantity': int,
        'cumulative_overage_quantity': int,
        'estimated_brl_cents': int,
        'overage_status': str,
        'reported_quantity': Optional[int],
        'stripe_event_identifier': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: signal, detail, created_at.
AdminCampaignAbuseFinding = TypedDict(
    'AdminCampaignAbuseFinding',
    {
        'signal': str,
        'detail': str,
        'created_at': str,
    },
    total=False,
)


AdminCampaignApprovalCategory = TypedDict(
    'AdminCampaignApprovalCategory',
    {
        'id': Optional[str],
        'slug': Optional[str],
        'name': Optional[str],
        'kind': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, name, plan_name, has_payment_method, campaign_count, reviewed_campaign_count.
AdminCampaignApprovalOrganization = TypedDict(
    'AdminCampaignApprovalOrganization',
    {
        'id': str,
        'name': str,
        'plan_name': str,
        'has_payment_method': bool,
        'payment_method_fingerprint': Optional[str],
        'campaign_count': int,
        'reviewed_campaign_count': int,
        'first_large_campaign_approved_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, name, status, waiting_since, waiting_seconds, audience_size, audience_kind, category, template, organization, abuse_findings.
AdminCampaignApprovalQueueItem = TypedDict(
    'AdminCampaignApprovalQueueItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'name': str,
        'status': str,
        'waiting_since': str,
        'waiting_seconds': int,
        'audience_size': int,
        'audience_kind': str,
        'audience_name': Optional[str],
        'from_domain': Optional[str],
        'category': 'AdminCampaignApprovalCategory',
        'template': 'AdminCampaignApprovalTemplate',
        'organization': 'AdminCampaignApprovalOrganization',
        'abuse_findings': list['AdminCampaignAbuseFinding'],
        'requester_label': Optional[str],
    },
    total=False,
)


AdminCampaignApprovalTemplate = TypedDict(
    'AdminCampaignApprovalTemplate',
    {
        'id': Optional[str],
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, organization_name.
AdminCandidateOrganization = TypedDict(
    'AdminCandidateOrganization',
    {
        'organization_id': str,
        'organization_name': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: category_id, slug, name, is_required, default_opt_in, is_archived, preference_status, would_send.
AdminCategoryConsentEvidence = TypedDict(
    'AdminCategoryConsentEvidence',
    {
        'category_id': str,
        'slug': str,
        'name': str,
        'is_required': bool,
        'default_opt_in': bool,
        'is_archived': bool,
        'preference_status': str,
        'consent_granted_at': Optional[str],
        'consent_source': Optional[str],
        'opted_out_at': Optional[str],
        'opted_out_reason': Optional[str],
        'opted_out_source': Optional[str],
        'last_changed_at': Optional[str],
        'would_send': bool,
        'block_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: reason.
AdminDeliveryBlockSummary = TypedDict(
    'AdminDeliveryBlockSummary',
    {
        'reason': str,
        'detail': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, status, mode, channel, from_address, is_raw_mode, created_at, partition, timeline, webhook_attempts, resends.
AdminDeliveryDetailResponse = TypedDict(
    'AdminDeliveryDetailResponse',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'status': str,
        'mode': str,
        'channel': str,
        'provider': Optional[str],
        'provider_message_id': Optional[str],
        'recipient_email': Optional[str],
        'recipient_id': Optional[str],
        'from_address': str,
        'from_name': Optional[str],
        'correlation_id': Optional[str],
        'campaign_id': Optional[str],
        'notification_type_id': Optional[str],
        'notification_type_key': Optional[str],
        'notification_category_id': Optional[str],
        'notification_category_slug': Optional[str],
        'template_version_id': Optional[str],
        'is_raw_mode': bool,
        'created_at': str,
        'started_at': Optional[str],
        'sent_at': Optional[str],
        'failed_at': Optional[str],
        'failure_reason': Optional[str],
        'suppression': Optional['AdminSuppressionEvidence'],
        'partition': 'AdminDeliveryPartition',
        'block': Optional['AdminDeliveryBlockSummary'],
        'timeline': list['AdminDeliveryEvent'],
        'webhook_attempts': list['AdminDeliveryWebhookAttempt'],
        'resend_of': Optional['AdminDeliveryResendLink'],
        'resends': list['AdminDeliveryResendLink'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, type, channel, occurred_at, payload.
AdminDeliveryEvent = TypedDict(
    'AdminDeliveryEvent',
    {
        'id': str,
        'type': str,
        'channel': str,
        'provider': Optional[str],
        'provider_event_id': Optional[str],
        'occurred_at': str,
        'payload': dict[str, str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: mode, created_at, table.
AdminDeliveryPartition = TypedDict(
    'AdminDeliveryPartition',
    {
        'mode': str,
        'created_at': str,
        'table': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, status, created_at.
AdminDeliveryResendLink = TypedDict(
    'AdminDeliveryResendLink',
    {
        'id': str,
        'status': str,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, status, mode, channel, from_address, created_at.
AdminDeliverySummary = TypedDict(
    'AdminDeliverySummary',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'status': str,
        'mode': str,
        'channel': str,
        'recipient_email': Optional[str],
        'from_address': str,
        'correlation_id': Optional[str],
        'block_reason': Optional[str],
        'created_at': str,
        'sent_at': Optional[str],
        'failed_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, customer_webhook_id, webhook_url, event_type, attempt_number, latency_ms, succeeded, attempted_at.
AdminDeliveryWebhookAttempt = TypedDict(
    'AdminDeliveryWebhookAttempt',
    {
        'id': str,
        'customer_webhook_id': str,
        'webhook_url': str,
        'event_id': Optional[str],
        'event_type': str,
        'attempt_number': int,
        'status_code': Optional[int],
        'latency_ms': int,
        'error': Optional[str],
        'succeeded': bool,
        'attempted_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: provider, recipient, internal, unknown.
AdminDlqCauseCounts = TypedDict(
    'AdminDlqCauseCounts',
    {
        'provider': int,
        'recipient': int,
        'internal': int,
        'unknown': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, status, mode, channel, from_domain, cause, created_at, failed_at, can_replay.
AdminDlqEmailSendItem = TypedDict(
    'AdminDlqEmailSendItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'status': str,
        'mode': str,
        'channel': str,
        'recipient_email': Optional[str],
        'from_domain': str,
        'cause': str,
        'created_at': str,
        'failed_at': str,
        'can_replay': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, contact_list_id, contact_list_name, status, total_rows, processed_rows, created_count, updated_count, skipped_count, error_count, error_report_available, created_at.
AdminFailedImportItem = TypedDict(
    'AdminFailedImportItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'contact_list_id': str,
        'contact_list_name': str,
        'status': str,
        'file_name': Optional[str],
        'total_rows': int,
        'processed_rows': int,
        'created_count': int,
        'updated_count': int,
        'skipped_count': int,
        'error_count': int,
        'error_report_available': bool,
        'failure_reason': Optional[str],
        'started_at': Optional[str],
        'completed_at': Optional[str],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: feature, organizations.
AdminFeatureInterestCount = TypedDict(
    'AdminFeatureInterestCount',
    {
        'feature': str,
        'organizations': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, feature, organization_id, organization_name, organization_slug, requested_at.
AdminFeatureInterestResponse = TypedDict(
    'AdminFeatureInterestResponse',
    {
        'id': str,
        'feature': str,
        'organization_id': str,
        'organization_name': str,
        'organization_slug': str,
        'requested_by': Optional[str],
        'requested_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: features.
AdminFeatureInterestSummaryResponse = TypedDict(
    'AdminFeatureInterestSummaryResponse',
    {
        'features': list['AdminFeatureInterestCount'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: key, at_least.
AdminHomeCounterResponse = TypedDict(
    'AdminHomeCounterResponse',
    {
        'key': str,
        'count': Optional[int],
        'at_least': bool,
        'unavailable_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: generated_at, thresholds, counters, ses.
AdminHomeResponse = TypedDict(
    'AdminHomeResponse',
    {
        'generated_at': str,
        'thresholds': 'AdminHomeThresholdsResponse',
        'counters': list['AdminHomeCounterResponse'],
        'ses': 'AdminHomeSesResponse',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: available.
AdminHomeSesResponse = TypedDict(
    'AdminHomeSesResponse',
    {
        'available': bool,
        'unavailable_reason': Optional[str],
        'sandbox': Optional[bool],
        'sending_enabled': Optional[bool],
        'daily_quota': Optional[float],
        'sent_last24h': Optional[float],
        'quota_used_percent': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: sender_domain_pending_hours, new_leads_cap.
AdminHomeThresholdsResponse = TypedDict(
    'AdminHomeThresholdsResponse',
    {
        'sender_domain_pending_hours': int,
        'new_leads_cap': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, email, created_at, updated_at, status.
AdminLeadResponse = TypedDict(
    'AdminLeadResponse',
    {
        'id': str,
        'email': str,
        'stack': Optional[str],
        'monthly_volume': Optional[str],
        'created_at': str,
        'updated_at': str,
        'notified_at': Optional[str],
        'status': str,
        'notes': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, name, key_prefix, environment, created_at.
AdminOrganizationApiKey = TypedDict(
    'AdminOrganizationApiKey',
    {
        'id': str,
        'name': str,
        'key_prefix': str,
        'environment': str,
        'last_used_at': Optional[str],
        'revoked_at': Optional[str],
        'expires_at': Optional[str],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, name, status, sent_count, failed_count, created_at.
AdminOrganizationCampaign = TypedDict(
    'AdminOrganizationCampaign',
    {
        'id': str,
        'name': str,
        'status': str,
        'scheduled_at': Optional[str],
        'started_at': Optional[str],
        'completed_at': Optional[str],
        'sent_count': int,
        'failed_count': int,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, name, slug, state, timezone, locale, test_domain_label, has_payment_method, created_at, plan, usage, reputation, domains, api_keys, webhooks, members, recent_campaigns, overrides, webhook_attempts, require_marketing_double_opt_in, reputation_tier.
AdminOrganizationDetailResponse = TypedDict(
    'AdminOrganizationDetailResponse',
    {
        'id': str,
        'name': str,
        'slug': str,
        'state': str,
        'billing_email': Optional[str],
        'timezone': str,
        'locale': str,
        'default_sender_email': Optional[str],
        'test_domain_label': str,
        'has_payment_method': bool,
        'trial_ends_at': Optional[str],
        'archived_at': Optional[str],
        'created_at': str,
        'plan': 'AdminOrganizationPlan',
        'usage': 'AdminOrganizationUsage',
        'reputation': 'AdminOrganizationReputation',
        'domains': list['AdminOrganizationDomain'],
        'api_keys': list['AdminOrganizationApiKey'],
        'webhooks': list['AdminOrganizationWebhook'],
        'members': list['AdminOrganizationMember'],
        'recent_campaigns': list['AdminOrganizationCampaign'],
        'overrides': list['AdminOrganizationOverrideSummary'],
        'webhook_attempts': list['AdminOrganizationWebhookAttempt'],
        'require_marketing_double_opt_in': bool,
        'reputation_tier': 'AdminOrganizationReputationTier',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, domain, status, is_managed, failed_check_count.
AdminOrganizationDomain = TypedDict(
    'AdminOrganizationDomain',
    {
        'id': str,
        'domain': str,
        'status': str,
        'is_managed': bool,
        'verified_at': Optional[str],
        'last_checked_at': Optional[str],
        'failed_check_count': int,
        'last_check_error': Optional[str],
        'spf_status': Optional[str],
        'dmarc_status': Optional[str],
        'mx_status': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: clerk_user_id, email, role, status, joined_at.
AdminOrganizationMember = TypedDict(
    'AdminOrganizationMember',
    {
        'clerk_user_id': str,
        'email': str,
        'display_name': Optional[str],
        'role': str,
        'status': str,
        'joined_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: quantity, price_per_thousand_brl_cents, estimated_brl_cents.
AdminOrganizationOverage = TypedDict(
    'AdminOrganizationOverage',
    {
        'quantity': int,
        'price_per_thousand_brl_cents': int,
        'estimated_brl_cents': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, active, reason, created_at.
AdminOrganizationOverrideSummary = TypedDict(
    'AdminOrganizationOverrideSummary',
    {
        'id': str,
        'active': bool,
        'additional_monthly_deliveries': Optional[int],
        'requires_campaign_approval': Optional[bool],
        'sending_suspended': Optional[bool],
        'expires_at': Optional[str],
        'reason': str,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: code, name, price_brl_cents, included_deliveries, billing_cycle.
AdminOrganizationPlan = TypedDict(
    'AdminOrganizationPlan',
    {
        'code': str,
        'name': str,
        'price_brl_cents': int,
        'included_deliveries': int,
        'started_at': Optional[str],
        'billing_cycle': str,
        'paid_until': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: total, delivered, bounced, complained, bounce_rate, complaint_rate.
AdminOrganizationReputation = TypedDict(
    'AdminOrganizationReputation',
    {
        'total': int,
        'delivered': int,
        'bounced': int,
        'complained': int,
        'bounce_rate': float,
        'complaint_rate': float,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: tier, rise_locked, marketing_used, history.
AdminOrganizationReputationTier = TypedDict(
    'AdminOrganizationReputationTier',
    {
        'tier': int,
        'source': Optional[str],
        'changed_at': Optional[str],
        'rise_locked': bool,
        'marketing_limit': Optional[int],
        'marketing_used': int,
        'history': list['ReputationTierChangeResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, name, slug, state, plan_code, plan_name, created_at, volume_30d.
AdminOrganizationSummary = TypedDict(
    'AdminOrganizationSummary',
    {
        'id': str,
        'name': str,
        'slug': str,
        'state': str,
        'plan_code': str,
        'plan_name': str,
        'billing_email': Optional[str],
        'plan_started_at': Optional[str],
        'trial_ends_at': Optional[str],
        'archived_at': Optional[str],
        'created_at': str,
        'volume_30d': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: deliveries_this_month, transactional_this_month, marketing_this_month, volume_30d, included_deliveries, effective_included_deliveries.
AdminOrganizationUsage = TypedDict(
    'AdminOrganizationUsage',
    {
        'deliveries_this_month': int,
        'transactional_this_month': int,
        'marketing_this_month': int,
        'volume_30d': int,
        'included_deliveries': int,
        'additional_monthly_deliveries': Optional[int],
        'effective_included_deliveries': int,
        'overage': Optional['AdminOrganizationOverage'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, url, status, events, consecutive_failures.
AdminOrganizationWebhook = TypedDict(
    'AdminOrganizationWebhook',
    {
        'id': str,
        'url': str,
        'status': str,
        'events': list[str],
        'consecutive_failures': int,
        'last_success_at': Optional[str],
        'last_failure_at': Optional[str],
        'auto_disabled_at': Optional[str],
        'auto_disabled_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, webhook_id, event_type, attempt_number, latency_ms, succeeded, attempted_at.
AdminOrganizationWebhookAttempt = TypedDict(
    'AdminOrganizationWebhookAttempt',
    {
        'id': str,
        'webhook_id': str,
        'event_id': Optional[str],
        'event_type': str,
        'attempt_number': int,
        'status_code': Optional[int],
        'latency_ms': int,
        'error': Optional[str],
        'succeeded': bool,
        'attempted_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: plan, used, limit, is_trial, has_payment_method, blocks_transactional, blocks_marketing.
AdminQuotaEvidence = TypedDict(
    'AdminQuotaEvidence',
    {
        'plan': str,
        'used': int,
        'limit': int,
        'is_trial': bool,
        'has_payment_method': bool,
        'override_expires_at': Optional[str],
        'blocks_transactional': bool,
        'blocks_marketing': bool,
        'reputation_tier': int,
        'marketing_used': int,
        'tier_marketing_limit': Optional[int],
        'blocks_marketing_by_tier': bool,
    },
    total=False,
)


AdminRedispatchCampaignRequest = TypedDict(
    'AdminRedispatchCampaignRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


AdminRemoveSuppressionRequest = TypedDict(
    'AdminRemoveSuppressionRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


AdminReprocessImportRequest = TypedDict(
    'AdminReprocessImportRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type, match, id, label, href.
AdminSearchResult = TypedDict(
    'AdminSearchResult',
    {
        'type': str,
        'match': str,
        'id': str,
        'label': str,
        'description': Optional[str],
        'organization_id': Optional[str],
        'organization_name': Optional[str],
        'href': str,
        'key_prefix': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email, verdict, blocking_reasons, candidate_organizations, categories, has_verified_sender_domain, sender_domains, sending_suspended, platform_paused, requires_verified_sender_domain, organization_archived, recent_dead_letter_count, recent_deliveries.
AdminSendDiagnosticsResponse = TypedDict(
    'AdminSendDiagnosticsResponse',
    {
        'organization_id': Optional[str],
        'organization_name': Optional[str],
        'email': str,
        'recipient_id': Optional[str],
        'verdict': str,
        'blocking_reasons': list[str],
        'candidate_organizations': list['AdminCandidateOrganization'],
        'suppression': Optional['AdminSuppressionEvidence'],
        'categories': list['AdminCategoryConsentEvidence'],
        'quota': Optional['AdminQuotaEvidence'],
        'evaluated_sender_domain': Optional[str],
        'has_verified_sender_domain': bool,
        'sender_domains': list['AdminSenderDomainEvidence'],
        'sending_suspended': bool,
        'platform_paused': bool,
        'requires_verified_sender_domain': bool,
        'max_deliveries_per_hour': Optional[int],
        'deliveries_in_throttle_window': Optional[int],
        'organization_archived': bool,
        'recent_dead_letter_count': int,
        'recent_deliveries': list['AdminDeliverySummary'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, domain, status, managed, failed_check_count, dkim, dns_records, created_at, updated_at.
AdminSenderDomainDetailResponse = TypedDict(
    'AdminSenderDomainDetailResponse',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'domain': str,
        'nickname': Optional[str],
        'status': str,
        'managed': bool,
        'verified_at': Optional[str],
        'last_checked_at': Optional[str],
        'failed_check_count': int,
        'last_check_error': Optional[str],
        'dkim': 'DkimStatusResponse',
        'spf': Optional['DnsCheckBlockResponse'],
        'dmarc': Optional['DnsCheckBlockResponse'],
        'mx': Optional['DnsCheckBlockResponse'],
        'dns_records': list['DnsRecordResponse'],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, domain, status, failed_check_count, managed.
AdminSenderDomainEvidence = TypedDict(
    'AdminSenderDomainEvidence',
    {
        'id': str,
        'domain': str,
        'status': str,
        'spf_status': Optional[str],
        'dmarc_status': Optional[str],
        'mx_status': Optional[str],
        'failed_check_count': int,
        'last_check_error': Optional[str],
        'verified_at': Optional[str],
        'last_checked_at': Optional[str],
        'managed': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, domain, status, managed, failed_check_count, created_at.
AdminSenderDomainItem = TypedDict(
    'AdminSenderDomainItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'domain': str,
        'status': str,
        'managed': bool,
        'verified_at': Optional[str],
        'last_checked_at': Optional[str],
        'failed_check_count': int,
        'last_check_error': Optional[str],
        'pending_for_hours': Optional[int],
        'created_at': str,
        'spf': Optional['DnsCheckBlockResponse'],
        'dmarc': Optional['DnsCheckBlockResponse'],
        'mx': Optional['DnsCheckBlockResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, name, status, audience_kind, audience_snapshot_count, audience_snapshot_estimate, snapshot_progress_percent, eligible_count, eligible_without_delivery_count, dispatched_count, sent_count, failed_count, updated_at, created_at.
AdminStuckCampaignItem = TypedDict(
    'AdminStuckCampaignItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'name': str,
        'status': str,
        'audience_kind': str,
        'audience_name': Optional[str],
        'audience_snapshot_count': int,
        'audience_snapshot_estimate': int,
        'snapshot_progress_percent': int,
        'eligible_count': int,
        'eligible_without_delivery_count': int,
        'dispatched_count': int,
        'sent_count': int,
        'failed_count': int,
        'segment_is_valid': Optional[bool],
        'segment_validation_error': Optional[str],
        'scheduled_at': Optional[str],
        'started_at': Optional[str],
        'updated_at': str,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, reason, source, is_irrevocable, created_at.
AdminSuppressionEvidence = TypedDict(
    'AdminSuppressionEvidence',
    {
        'id': str,
        'reason': str,
        'source': str,
        'is_irrevocable': bool,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, email, reason, source, is_irrevocable, created_at.
AdminSuppressionItem = TypedDict(
    'AdminSuppressionItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'email': str,
        'reason': str,
        'source': str,
        'is_irrevocable': bool,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: domain, origin_organization_id, consumed_at.
AdminTrialDomainHistoryItem = TypedDict(
    'AdminTrialDomainHistoryItem',
    {
        'domain': str,
        'origin_organization_id': str,
        'origin_organization_name': Optional[str],
        'consumed_at': str,
        'released_at': Optional[str],
        'release_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, customer_webhook_id, webhook_status, event_type, correlation_id, occurred_at, last_attempt_at, total_attempts, can_replay.
AdminWebhookDeadLetterItem = TypedDict(
    'AdminWebhookDeadLetterItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'customer_webhook_id': str,
        'webhook_status': str,
        'event_type': str,
        'event_id': Optional[str],
        'correlation_id': str,
        'occurred_at': str,
        'last_attempt_at': str,
        'total_attempts': int,
        'failure_summary': Optional[str],
        'replayed_at': Optional[str],
        'can_replay': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: dead_letter_ids.
AdminWebhookDeadLetterReplayRequest = TypedDict(
    'AdminWebhookDeadLetterReplayRequest',
    {
        'dead_letter_ids': list[str],
        'reason': Optional[str],
        'dry_run': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: requested, replayed, skipped, dry_run, replayed_dead_letter_ids.
AdminWebhookDeadLetterReplayResponse = TypedDict(
    'AdminWebhookDeadLetterReplayResponse',
    {
        'requested': int,
        'replayed': int,
        'skipped': list['AdminWebhookDeadLetterSkip'],
        'dry_run': bool,
        'replayed_dead_letter_ids': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: dead_letter_id, reason.
AdminWebhookDeadLetterSkip = TypedDict(
    'AdminWebhookDeadLetterSkip',
    {
        'dead_letter_id': str,
        'reason': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, organization_name, url, status, events, consecutive_failures, pending_dead_letters.
AdminWebhookHealthItem = TypedDict(
    'AdminWebhookHealthItem',
    {
        'id': str,
        'organization_id': str,
        'organization_name': str,
        'url': str,
        'status': str,
        'events': list[str],
        'consecutive_failures': int,
        'last_success_at': Optional[str],
        'last_failure_at': Optional[str],
        'auto_disabled_at': Optional[str],
        'auto_disabled_reason': Optional[str],
        'pending_dead_letters': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email, role, deliverable.
AllowedTestRecipientResponse = TypedDict(
    'AllowedTestRecipientResponse',
    {
        'email': str,
        'role': str,
        'deliverable': bool,
        'verification_status': Optional[str],
    },
    total=False,
)


ArchiveTemplateRequest = TypedDict(
    'ArchiveTemplateRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: phone.
AuthorizeWhatsAppTestRecipientRequest = TypedDict(
    'AuthorizeWhatsAppTestRecipientRequest',
    {
        'phone': str,
    },
    total=False,
)


BackfillCustomersRequest = TypedDict(
    'BackfillCustomersRequest',
    {
        'reason': Optional[str],
        'dry_run': bool,
    },
    total=False,
)


BillingBackfillRequest = TypedDict(
    'BillingBackfillRequest',
    {
        'reason': Optional[str],
        'dry_run': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: kind.
CampaignApprovalResponse = TypedDict(
    'CampaignApprovalResponse',
    {
        'kind': str,
        'requested_at': Optional[str],
        'requested_by_label': Optional[str],
        'requested_by_user_id': Optional[str],
        'reviewed_at': Optional[str],
        'decided_by_label': Optional[str],
        'rejection_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: attribute_key, attribute_type.
CampaignAttributeResponse = TypedDict(
    'CampaignAttributeResponse',
    {
        'attribute_key': str,
        'attribute_type': str,
        'label': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: kind, id.
CampaignAudienceResponse = TypedDict(
    'CampaignAudienceResponse',
    {
        'kind': str,
        'id': str,
        'total': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: estimated_completion_at.
CampaignBudgetPacingResponse = TypedDict(
    'CampaignBudgetPacingResponse',
    {
        'estimated_completion_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, template_id.
CampaignChannelRequest = TypedDict(
    'CampaignChannelRequest',
    {
        'channel': str,
        'template_id': str,
        'whatsapp_phone_number_id': Optional[str],
        'whatsapp_template_publication_id': Optional[str],
        'shared_media_asset_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel.
CampaignChannelResponse = TypedDict(
    'CampaignChannelResponse',
    {
        'channel': str,
        'template_id': Optional[str],
        'whatsapp_phone_number_id': Optional[str],
        'whatsapp_template_publication_id': Optional[str],
        'shared_media_asset_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, eligible, sent, delivered, read, failed, skipped, skip_reasons.
CampaignChannelStatsResponse = TypedDict(
    'CampaignChannelStatsResponse',
    {
        'channel': str,
        'eligible': int,
        'sent': int,
        'delivered': int,
        'read': int,
        'failed': int,
        'skipped': int,
        'skip_reasons': dict[str, int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: covered, total, reasons.
CampaignCoverageResponse = TypedDict(
    'CampaignCoverageResponse',
    {
        'covered': int,
        'total': int,
        'reasons': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: code, label, count, counted, refunded.
CampaignFailureStatsResponse = TypedDict(
    'CampaignFailureStatsResponse',
    {
        'code': str,
        'label': str,
        'count': int,
        'counted': int,
        'refunded': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, status, schedule_kind, eligible_count, sent_count, created_at.
CampaignListItem = TypedDict(
    'CampaignListItem',
    {
        'id': str,
        'slug': str,
        'name': str,
        'status': str,
        'schedule_kind': str,
        'scheduled_at': Optional[str],
        'eligible_count': int,
        'sent_count': int,
        'created_at': str,
        'archived_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: code, severity.
CampaignPreflightBlocker = TypedDict(
    'CampaignPreflightBlocker',
    {
        'code': str,
        'severity': str,
        'channel': Optional[str],
        'cta': Optional[str],
        'missing_fields': Optional[list[str]],
        'variables': Optional[list['CampaignVariableBlockerDetail']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: campaign_id, recipients, deliveries, channels, quota_used, quota_limit, quota_remaining, quota_available, quota_reserved, requires_approval, blockers.
CampaignPreflightResponse = TypedDict(
    'CampaignPreflightResponse',
    {
        'campaign_id': str,
        'recipients': int,
        'deliveries': int,
        'channels': list['ChannelPreflightResponse'],
        'quota_used': int,
        'quota_limit': int,
        'quota_remaining': int,
        'quota_available': bool,
        'quota_reserved': bool,
        'requires_approval': bool,
        'blockers': list['CampaignPreflightBlocker'],
        'reputation_tier': int,
        'reputation_tier_limit': Optional[int],
        'reputation_tier_used': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, eligibility, result.
CampaignRecipientChannelItem = TypedDict(
    'CampaignRecipientChannelItem',
    {
        'channel': str,
        'masked_destination': Optional[str],
        'eligibility': str,
        'eligibility_reason': Optional[str],
        'result': str,
        'delivery_id': Optional[str],
        'dispatched_at': Optional[str],
        'delivered_at': Optional[str],
        'read_at': Optional[str],
        'failed_at': Optional[str],
        'failure': Optional['DeliveryFailureResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient_id, eligibility, open_count, click_count.
CampaignRecipientItem = TypedDict(
    'CampaignRecipientItem',
    {
        'recipient_id': str,
        'email_snapshot': Optional[str],
        'eligibility': str,
        'eligibility_reason': Optional[str],
        'dispatched_at': Optional[str],
        'delivered_at': Optional[str],
        'bounced_at': Optional[str],
        'complained_at': Optional[str],
        'open_count': int,
        'click_count': int,
        'unsubscribed_at': Optional[str],
        'channels': list['CampaignRecipientChannelItem'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, status, audience_kind, variable_bindings, schedule_kind, eligible_count, sent_count, failed_count, skipped_count, created_at, updated_at, ab_enabled, is_recurrence_template, occurrence_count, channels.
CampaignResponse = TypedDict(
    'CampaignResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'status': str,
        'notification_category_id': Optional[str],
        'audience_kind': str,
        'audience_id': Optional[str],
        'from_address': Optional[str],
        'from_name': Optional[str],
        'reply_to': Optional[str],
        'subject_template': Optional[str],
        'preheader': Optional[str],
        'template_id': Optional[str],
        'template_version_id': Optional[str],
        'variable_bindings': dict[str, 'VariableBindingResponse'],
        'schedule_kind': str,
        'scheduled_at': Optional[str],
        'started_at': Optional[str],
        'completed_at': Optional[str],
        'audience_snapshot_count': Optional[int],
        'eligible_count': int,
        'sent_count': int,
        'failed_count': int,
        'skipped_count': int,
        'created_at': str,
        'updated_at': str,
        'archived_at': Optional[str],
        'ab_enabled': bool,
        'ab_mode': Optional[str],
        'ab_test_percentage': Optional[int],
        'ab_test_window_hours': Optional[int],
        'ab_metric': Optional[str],
        'ab_winner_variant_id': Optional[str],
        'ab_winner_decided_at': Optional[str],
        'is_recurrence_template': bool,
        'recurrence_rule': Optional[str],
        'recurrence_timezone': Optional[str],
        'recurrence_start_at': Optional[str],
        'recurrence_end_at': Optional[str],
        'max_occurrences': Optional[int],
        'next_occurrence_at': Optional[str],
        'occurrence_count': int,
        'parent_campaign_id': Optional[str],
        'channels': list['CampaignChannelResponse'],
        'approval': Optional['CampaignApprovalResponse'],
        'budget_pacing': Optional['CampaignBudgetPacingResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: approved.
CampaignReviewRequest = TypedDict(
    'CampaignReviewRequest',
    {
        'approved': bool,
        'notes': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: campaign_id, total_audience, eligible, sent, delivered, bounced, complained, total_opens, unique_opens, total_clicks, unique_clicks, unsubscribed.
CampaignStatsResponse = TypedDict(
    'CampaignStatsResponse',
    {
        'campaign_id': str,
        'total_audience': int,
        'eligible': int,
        'sent': int,
        'delivered': int,
        'bounced': int,
        'complained': int,
        'total_opens': int,
        'unique_opens': int,
        'total_clicks': int,
        'unique_clicks': int,
        'unsubscribed': int,
        'computed_at': Optional[str],
        'channels': list['CampaignChannelStatsResponse'],
        'combined_reach': int,
        'deliveries': int,
        'unreachable_recipients': int,
        'partial_failure': bool,
        'failed': int,
        'failure_reasons': dict[str, int],
        'failure_breakdown': list['CampaignFailureStatsResponse'],
        'quota_refunded': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, reasons.
CampaignVariableBlockerDetail = TypedDict(
    'CampaignVariableBlockerDetail',
    {
        'name': str,
        'source': Optional[str],
        'key': Optional[str],
        'covered': Optional[int],
        'total': Optional[int],
        'fallback': Optional[str],
        'reasons': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, type, required, supported, persisted, from_campaign_content.
CampaignVariableResponse = TypedDict(
    'CampaignVariableResponse',
    {
        'name': str,
        'type': str,
        'required': bool,
        'fallback': Optional[str],
        'supported': bool,
        'binding': Optional['VariableBindingResponse'],
        'persisted': bool,
        'from_campaign_content': bool,
        'coverage': Optional['CampaignCoverageResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: system_fields, attributes, variables.
CampaignVariablesResponse = TypedDict(
    'CampaignVariablesResponse',
    {
        'template_id': Optional[str],
        'template_version_id': Optional[str],
        'audience': Optional['CampaignAudienceResponse'],
        'system_fields': list[str],
        'attributes': list['CampaignAttributeResponse'],
        'variables': list['CampaignVariableResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: plan.
ChangeOrganizationPlanRequest = TypedDict(
    'ChangeOrganizationPlanRequest',
    {
        'plan': str,
        'billing_cycle': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: role.
ChangeRoleRequest = TypedDict(
    'ChangeRoleRequest',
    {
        'role': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, deliveries, skipped, skip_reasons, capacity_available, cost_confirmed.
ChannelPreflightResponse = TypedDict(
    'ChannelPreflightResponse',
    {
        'channel': str,
        'deliveries': int,
        'skipped': int,
        'skip_reasons': dict[str, int],
        'capacity_available': bool,
        'capacity_reason': Optional[str],
        'estimated_cost': Optional[float],
        'cost_confirmed': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: state, code.
CompleteWhatsAppSetupRequest = TypedDict(
    'CompleteWhatsAppSetupRequest',
    {
        'state': str,
        'code': str,
        'provider_business_account_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data.
ContactAttributeListResponse = TypedDict(
    'ContactAttributeListResponse',
    {
        'data': list['ContactAttributeResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, attribute_key, attribute_type, is_active, created_at.
ContactAttributeResponse = TypedDict(
    'ContactAttributeResponse',
    {
        'id': str,
        'attribute_key': str,
        'attribute_type': str,
        'label': Optional[str],
        'is_active': bool,
        'last_seen_at': Optional[str],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient_id, added_source, added_at.
ContactListMemberItem = TypedDict(
    'ContactListMemberItem',
    {
        'recipient_id': str,
        'email': Optional[str],
        'name': Optional[str],
        'added_source': str,
        'added_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, member_count, created_at.
ContactListResponse = TypedDict(
    'ContactListResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'default_category_id': Optional[str],
        'member_count': int,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, name.
ControllerSubjectControllerRef = TypedDict(
    'ControllerSubjectControllerRef',
    {
        'id': str,
        'name': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, lead_id, lead_email, organization_id, converted_at.
ControllerSubjectConversionRecord = TypedDict(
    'ControllerSubjectConversionRecord',
    {
        'id': str,
        'lead_id': str,
        'lead_email': str,
        'organization_id': str,
        'organization_name': Optional[str],
        'converted_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject_email, generated_at, admin_operators, landing_leads, lead_conversions, organization_memberships, organization_invitations, processor_records, preserved.
ControllerSubjectExportResponse = TypedDict(
    'ControllerSubjectExportResponse',
    {
        'subject_email': str,
        'generated_at': str,
        'admin_operators': list['ControllerSubjectOperatorRecord'],
        'landing_leads': 'ControllerSubjectLeadSection',
        'lead_conversions': list['ControllerSubjectConversionRecord'],
        'organization_memberships': list['ControllerSubjectMembershipRecord'],
        'organization_invitations': list['ControllerSubjectInvitationRecord'],
        'processor_records': 'ControllerSubjectProcessorSection',
        'preserved': list['PreservedScope'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, email, role, status, created_at, expires_at.
ControllerSubjectInvitationRecord = TypedDict(
    'ControllerSubjectInvitationRecord',
    {
        'id': str,
        'organization_id': str,
        'organization_name': Optional[str],
        'email': str,
        'role': str,
        'status': str,
        'created_at': str,
        'expires_at': str,
        'accepted_at': Optional[str],
        'revoked_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, email, status, created_at, updated_at.
ControllerSubjectLeadRecord = TypedDict(
    'ControllerSubjectLeadRecord',
    {
        'id': str,
        'email': str,
        'stack': Optional[str],
        'monthly_volume': Optional[str],
        'status': str,
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: available, data.
ControllerSubjectLeadSection = TypedDict(
    'ControllerSubjectLeadSection',
    {
        'available': bool,
        'reason': Optional[str],
        'data': list['ControllerSubjectLeadRecord'],
    },
    total=False,
)


ControllerSubjectLookupRequest = TypedDict(
    'ControllerSubjectLookupRequest',
    {
        'subject_email': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, email, role, status, joined_at.
ControllerSubjectMembershipRecord = TypedDict(
    'ControllerSubjectMembershipRecord',
    {
        'id': str,
        'organization_id': str,
        'organization_name': Optional[str],
        'email': str,
        'display_name': Optional[str],
        'role': str,
        'status': str,
        'joined_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, email, role, created_at.
ControllerSubjectOperatorRecord = TypedDict(
    'ControllerSubjectOperatorRecord',
    {
        'id': str,
        'email': str,
        'role': str,
        'display_name': Optional[str],
        'created_at': str,
        'revoked_at': Optional[str],
        'last_seen_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient_count, controllers.
ControllerSubjectProcessorSection = TypedDict(
    'ControllerSubjectProcessorSection',
    {
        'recipient_count': int,
        'controllers': list['ControllerSubjectControllerRef'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: scope, action, count, ids.
ControllerSubjectScopeResult = TypedDict(
    'ControllerSubjectScopeResult',
    {
        'scope': str,
        'action': str,
        'count': int,
        'ids': list[str],
        'blocked_reason': Optional[str],
    },
    total=False,
)


ConvertLeadRequest = TypedDict(
    'ConvertLeadRequest',
    {
        'organization_name': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: lead_id, email, organization_id, organization_name, organization_slug, invitation_id, status, converted_at, converted_by, already_converted.
ConvertLeadResponse = TypedDict(
    'ConvertLeadResponse',
    {
        'lead_id': str,
        'email': str,
        'organization_id': str,
        'organization_name': str,
        'organization_slug': str,
        'invitation_id': str,
        'trial_ends_at': Optional[str],
        'status': str,
        'converted_at': str,
        'converted_by': str,
        'already_converted': bool,
        'lead_status_written': Optional[bool],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: count, is_approximate.
CountSegmentResponse = TypedDict(
    'CountSegmentResponse',
    {
        'count': int,
        'is_approximate': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, type.
CreateApiKeyRequest = TypedDict(
    'CreateApiKeyRequest',
    {
        'name': str,
        'type': str,
        'scope': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name.
CreateCampaignRequest = TypedDict(
    'CreateCampaignRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'notification_category_id': Optional[str],
        'audience_kind': Optional[str],
        'audience_id': Optional[str],
        'from_address': Optional[str],
        'from_name': Optional[str],
        'reply_to': Optional[str],
        'subject_template': Optional[str],
        'preheader': Optional[str],
        'template_id': Optional[str],
        'schedule_kind': Optional[str],
        'scheduled_at': Optional[str],
        'channels': Optional[list['CampaignChannelRequest']],
        'variable_bindings': Optional[dict[str, 'VariableBindingRequest']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: success_url, cancel_url.
CreateCheckoutSessionRequest = TypedDict(
    'CreateCheckoutSessionRequest',
    {
        'success_url': str,
        'cancel_url': str,
        'plan': str,
        'billing_cycle': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name.
CreateContactListRequest = TypedDict(
    'CreateContactListRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'default_category_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: url, events.
CreateCustomerWebhookRequest = TypedDict(
    'CreateCustomerWebhookRequest',
    {
        'url': str,
        'events': list[str],
        'description': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: webhook, secret.
CreateCustomerWebhookResponse = TypedDict(
    'CreateCustomerWebhookResponse',
    {
        'webhook': 'CustomerWebhookResponse',
        'secret': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: controller_organization_id, received_at.
CreateDataSubjectRequest = TypedDict(
    'CreateDataSubjectRequest',
    {
        'subject_email': Optional[str],
        'source': Optional[str],
        'request_type': Optional[str],
        'controller_organization_id': str,
        'received_at': str,
        'notes': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name, kind, is_required, default_opt_in.
CreateNotificationCategoryRequest = TypedDict(
    'CreateNotificationCategoryRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'kind': str,
        'is_required': bool,
        'default_opt_in': bool,
        'display_order': Optional[int],
        'unsubscribe_redirect_url': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name.
CreateNotificationTypeRequest = TypedDict(
    'CreateNotificationTypeRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'is_active': Optional[bool],
        'channels': Optional[list['NotificationTypeChannelRequest']],
        'notification_category_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, is_active, notification_category_id, channels, created_at, updated_at.
CreateNotificationTypeResponse = TypedDict(
    'CreateNotificationTypeResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'is_active': bool,
        'notification_category_id': str,
        'channels': list['NotificationTypeChannelResponse'],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: return_url.
CreatePortalSessionRequest = TypedDict(
    'CreatePortalSessionRequest',
    {
        'return_url': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name, definition.
CreateSegmentRequest = TypedDict(
    'CreateSegmentRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'definition': Any,
        'base_source': Optional[str],
        'base_contact_list_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: domain.
CreateSenderDomainRequest = TypedDict(
    'CreateSenderDomainRequest',
    {
        'domain': str,
        'nickname': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: sender_domain_id, local_part.
CreateSenderIdentityRequest = TypedDict(
    'CreateSenderIdentityRequest',
    {
        'sender_domain_id': str,
        'local_part': str,
        'display_name': Optional[str],
        'reply_to': Optional[str],
        'set_as_default': Optional[bool],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email, reason.
CreateSuppressionRequest = TypedDict(
    'CreateSuppressionRequest',
    {
        'email': str,
        'reason': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name.
CreateTemplateRequest = TypedDict(
    'CreateTemplateRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'from_address': Optional[str],
        'subject': Optional[str],
        'body': Optional[str],
        'text_body': Optional[str],
        'document': Optional[dict[str, Any]],
        'variables': Optional[list['VariableDeclarationDto']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: key, name, weight, is_control.
CreateVariantRequest = TypedDict(
    'CreateVariantRequest',
    {
        'key': str,
        'name': str,
        'weight': int,
        'is_control': bool,
        'subject_template': Optional[str],
        'template_version_id': Optional[str],
        'from_name': Optional[str],
        'preheader': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: connection_id, country_iso.
CreateWhatsAppNumberProvisioningRequest = TypedDict(
    'CreateWhatsAppNumberProvisioningRequest',
    {
        'connection_id': str,
        'country_iso': str,
        'preferred_area_code': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: source_connection_id, target_connection_id, cutover_at.
CreateWhatsAppProviderMigrationRequest = TypedDict(
    'CreateWhatsAppProviderMigrationRequest',
    {
        'source_connection_id': str,
        'target_connection_id': str,
        'cutover_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name, category, components.
CreateWhatsAppTemplateRequest = TypedDict(
    'CreateWhatsAppTemplateRequest',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'category': str,
        'language': Optional[str],
        'components': list['WhatsAppTemplateComponentDto'],
        'variable_examples': Optional[dict[str, str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAbuseFindingItem = TypedDict(
    'CursorPageOfAbuseFindingItem',
    {
        'data': list['AbuseFindingItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminCampaignApprovalQueueItem = TypedDict(
    'CursorPageOfAdminCampaignApprovalQueueItem',
    {
        'data': list['AdminCampaignApprovalQueueItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminDeliverySummary = TypedDict(
    'CursorPageOfAdminDeliverySummary',
    {
        'data': list['AdminDeliverySummary'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminFailedImportItem = TypedDict(
    'CursorPageOfAdminFailedImportItem',
    {
        'data': list['AdminFailedImportItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminFeatureInterestResponse = TypedDict(
    'CursorPageOfAdminFeatureInterestResponse',
    {
        'data': list['AdminFeatureInterestResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminLeadResponse = TypedDict(
    'CursorPageOfAdminLeadResponse',
    {
        'data': list['AdminLeadResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminOrganizationSummary = TypedDict(
    'CursorPageOfAdminOrganizationSummary',
    {
        'data': list['AdminOrganizationSummary'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminSearchResult = TypedDict(
    'CursorPageOfAdminSearchResult',
    {
        'data': list['AdminSearchResult'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminSenderDomainItem = TypedDict(
    'CursorPageOfAdminSenderDomainItem',
    {
        'data': list['AdminSenderDomainItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminStuckCampaignItem = TypedDict(
    'CursorPageOfAdminStuckCampaignItem',
    {
        'data': list['AdminStuckCampaignItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminSuppressionItem = TypedDict(
    'CursorPageOfAdminSuppressionItem',
    {
        'data': list['AdminSuppressionItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfAdminTrialDomainHistoryItem = TypedDict(
    'CursorPageOfAdminTrialDomainHistoryItem',
    {
        'data': list['AdminTrialDomainHistoryItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfCampaignListItem = TypedDict(
    'CursorPageOfCampaignListItem',
    {
        'data': list['CampaignListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfCampaignRecipientItem = TypedDict(
    'CursorPageOfCampaignRecipientItem',
    {
        'data': list['CampaignRecipientItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfContactListMemberItem = TypedDict(
    'CursorPageOfContactListMemberItem',
    {
        'data': list['ContactListMemberItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfContactListResponse = TypedDict(
    'CursorPageOfContactListResponse',
    {
        'data': list['ContactListResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfCustomerWebhookResponse = TypedDict(
    'CursorPageOfCustomerWebhookResponse',
    {
        'data': list['CustomerWebhookResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfDeliveryListItem = TypedDict(
    'CursorPageOfDeliveryListItem',
    {
        'data': list['DeliveryListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfImportJobResponse = TypedDict(
    'CursorPageOfImportJobResponse',
    {
        'data': list['ImportJobResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfMediaAssetListItem = TypedDict(
    'CursorPageOfMediaAssetListItem',
    {
        'data': list['MediaAssetListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfNotificationCategoryResponse = TypedDict(
    'CursorPageOfNotificationCategoryResponse',
    {
        'data': list['NotificationCategoryResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfNotificationTypeListItem = TypedDict(
    'CursorPageOfNotificationTypeListItem',
    {
        'data': list['NotificationTypeListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfOrganizationNoteItem = TypedDict(
    'CursorPageOfOrganizationNoteItem',
    {
        'data': list['OrganizationNoteItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfRecipientListItem = TypedDict(
    'CursorPageOfRecipientListItem',
    {
        'data': list['RecipientListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfSenderDomainListItem = TypedDict(
    'CursorPageOfSenderDomainListItem',
    {
        'data': list['SenderDomainListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfSenderIdentityResponse = TypedDict(
    'CursorPageOfSenderIdentityResponse',
    {
        'data': list['SenderIdentityResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfSuppressionResponse = TypedDict(
    'CursorPageOfSuppressionResponse',
    {
        'data': list['SuppressionResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfTemplateListItem = TypedDict(
    'CursorPageOfTemplateListItem',
    {
        'data': list['TemplateListItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfTemplateVersionResponse = TypedDict(
    'CursorPageOfTemplateVersionResponse',
    {
        'data': list['TemplateVersionResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
CursorPageOfWebhookAttemptResponse = TypedDict(
    'CursorPageOfWebhookAttemptResponse',
    {
        'data': list['WebhookAttemptResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, url, events, status, secret_prefix, consecutive_failures, created_at, updated_at.
CustomerWebhookResponse = TypedDict(
    'CustomerWebhookResponse',
    {
        'id': str,
        'url': str,
        'events': list[str],
        'status': str,
        'secret_prefix': str,
        'consecutive_failures': int,
        'last_success_at': Optional[str],
        'last_failure_at': Optional[str],
        'auto_disabled_at': Optional[str],
        'auto_disabled_reason': Optional[str],
        'description': Optional[str],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: enabled.
DashboardMaintenanceRequest = TypedDict(
    'DashboardMaintenanceRequest',
    {
        'enabled': bool,
        'message': Optional[str],
        'expected_end_at': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


DeleteOrganizationNoteRequest = TypedDict(
    'DeleteOrganizationNoteRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: confirm_name.
DeleteOrganizationRequest = TypedDict(
    'DeleteOrganizationRequest',
    {
        'confirm_name': str,
        'code': Optional[str],
    },
    total=False,
)


DeleteTemplateRequest = TypedDict(
    'DeleteTemplateRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type.
DeletionPreflightBlockerDto = TypedDict(
    'DeletionPreflightBlockerDto',
    {
        'type': str,
        'items': Optional[list['DeletionPreflightNotificationTypeRefDto']],
        'last_delivery_at': Optional[str],
        'count_24h': Optional[int],
        'archived_at': Optional[str],
        'message': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name.
DeletionPreflightNotificationTypeRefDto = TypedDict(
    'DeletionPreflightNotificationTypeRefDto',
    {
        'id': str,
        'slug': str,
        'name': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: blockers, can_delete, can_delete_with_force.
DeletionPreflightResponse = TypedDict(
    'DeletionPreflightResponse',
    {
        'blockers': list['DeletionPreflightBlockerDto'],
        'can_delete': bool,
        'can_delete_with_force': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, mode, delivery_mode, status, recipient, from, subject, rendered_html, metadata, events, resends, created_at.
DeliveryDetailResponse = TypedDict(
    'DeliveryDetailResponse',
    {
        'id': str,
        'mode': str,
        'delivery_mode': str,
        'status': str,
        'recipient': 'DeliveryRecipientResponse',
        'template': Optional['DeliveryTemplateResponse'],
        'notification_type': Optional['DeliveryNotificationTypeDetailResponse'],
        'from': 'DeliveryFromResponse',
        'subject': str,
        'rendered_html': str,
        'rendered_text': Optional[str],
        'metadata': dict[str, str],
        'variables': Optional[dict[str, Any]],
        'events': list['DeliveryEventResponse'],
        'resend_of_delivery_id': Optional[str],
        'resends': list[str],
        'created_at': str,
        'started_at': Optional[str],
        'sent_at': Optional[str],
        'delivered_at': Optional[str],
        'bounced_at': Optional[str],
        'opened_at': Optional[str],
        'clicked_at': Optional[str],
        'failed_at': Optional[str],
        'channel': str,
        'provider': Optional[str],
        'sender': Optional[str],
        'failure_reason': Optional[str],
        'failure': Optional['DeliveryFailureResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type, occurred_at, payload.
DeliveryEventResponse = TypedDict(
    'DeliveryEventResponse',
    {
        'type': str,
        'occurred_at': str,
        'payload': dict[str, str],
        'channel': str,
        'provider': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: code, label.
DeliveryFailureResponse = TypedDict(
    'DeliveryFailureResponse',
    {
        'code': str,
        'label': str,
        'quota': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: address.
DeliveryFromResponse = TypedDict(
    'DeliveryFromResponse',
    {
        'address': str,
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, mode, delivery_mode, status, recipient, subject, created_at.
DeliveryListItem = TypedDict(
    'DeliveryListItem',
    {
        'id': str,
        'mode': str,
        'delivery_mode': str,
        'status': str,
        'recipient': 'DeliveryRecipientResponse',
        'template': Optional['DeliveryTemplateResponse'],
        'notification_type': Optional['DeliveryNotificationTypeListResponse'],
        'subject': str,
        'created_at': str,
        'sent_at': Optional[str],
        'delivered_at': Optional[str],
        'bounced_at': Optional[str],
        'opened_at': Optional[str],
        'clicked_at': Optional[str],
        'channel': str,
        'provider': Optional[str],
        'sender': Optional[str],
        'failure': Optional['DeliveryFailureResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug.
DeliveryNotificationTypeDetailResponse = TypedDict(
    'DeliveryNotificationTypeDetailResponse',
    {
        'slug': str,
        'trigger_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug.
DeliveryNotificationTypeListResponse = TypedDict(
    'DeliveryNotificationTypeListResponse',
    {
        'slug': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email.
DeliveryRecipientResponse = TypedDict(
    'DeliveryRecipientResponse',
    {
        'email': str,
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug.
DeliveryTemplateResponse = TypedDict(
    'DeliveryTemplateResponse',
    {
        'id': str,
        'slug': str,
        'version': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject, mjml, text_body, variables, from_address.
DiffChangesResponse = TypedDict(
    'DiffChangesResponse',
    {
        'subject': 'TemplateFieldDiff',
        'mjml': 'TemplateTextDiff',
        'text_body': 'TemplateTextDiff',
        'variables': 'TemplateVariablesDiff',
        'from_address': 'TemplateFieldDiff',
        'change_summary': Optional[str],
        'document': Optional['TemplateDocumentDiff'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: from_version, to_version, changes.
DiffTemplateVersionResponse = TypedDict(
    'DiffTemplateVersionResponse',
    {
        'from_version': int,
        'to_version': int,
        'from_published_at': Optional[str],
        'to_published_at': Optional[str],
        'changes': 'DiffChangesResponse',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: status, tokens_count.
DkimStatusResponse = TypedDict(
    'DkimStatusResponse',
    {
        'status': str,
        'tokens_count': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: delivery_ids.
DlqReplayRequest = TypedDict(
    'DlqReplayRequest',
    {
        'delivery_ids': list[str],
        'reason': Optional[str],
        'dry_run': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: status.
DnsCheckBlockResponse = TypedDict(
    'DnsCheckBlockResponse',
    {
        'status': str,
        'record': Optional[str],
        'last_checked_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type, name, value.
DnsRecordResponse = TypedDict(
    'DnsRecordResponse',
    {
        'type': str,
        'name': str,
        'value': str,
        'purpose': Optional[str],
    },
    total=False,
)


EraseControllerSubjectRequest = TypedDict(
    'EraseControllerSubjectRequest',
    {
        'subject_email': Optional[str],
        'reason': Optional[str],
        'dry_run': bool,
        'confirmation': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject_email, dry_run, applied, blocked, scopes, preserved.
EraseControllerSubjectResponse = TypedDict(
    'EraseControllerSubjectResponse',
    {
        'subject_email': str,
        'dry_run': bool,
        'applied': bool,
        'blocked': bool,
        'scopes': list['ControllerSubjectScopeResult'],
        'preserved': list['PreservedScope'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient_id, erased_at, delivery_bodies_cleared, campaign_snapshots_anonymized, list_memberships_removed, engagement_deleted, suppressions_preserved, consent_trail_preserved, contact_points_removed.
EraseRecipientResponse = TypedDict(
    'EraseRecipientResponse',
    {
        'recipient_id': str,
        'erased_at': str,
        'delivery_bodies_cleared': int,
        'campaign_snapshots_anonymized': int,
        'list_memberships_removed': int,
        'engagement_deleted': bool,
        'suppressions_preserved': int,
        'consent_trail_preserved': int,
        'contact_points_removed': int,
    },
    total=False,
)


ExpireOrganizationOverrideRequest = TypedDict(
    'ExpireOrganizationOverrideRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: trial_ends_at.
ExtendOrganizationTrialRequest = TypedDict(
    'ExtendOrganizationTrialRequest',
    {
        'trial_ends_at': str,
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: url.
ExtractBrandRequest = TypedDict(
    'ExtractBrandRequest',
    {
        'url': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: status, brand_theme, message.
ExtractBrandResponse = TypedDict(
    'ExtractBrandResponse',
    {
        'status': str,
        'brand_theme': dict[str, str],
        'message': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: total_slots, remaining_slots, months.
FounderOfferResponse = TypedDict(
    'FounderOfferResponse',
    {
        'total_slots': int,
        'remaining_slots': int,
        'months': int,
        'available': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: image, brief, type, tone.
GenerateTemplateFromPrintForm = TypedDict(
    'GenerateTemplateFromPrintForm',
    {
        'image': str,
        'brief': str,
        'type': str,
        'tone': str,
        'language': Optional[str],
        'variables': Optional[str],
        'print_options': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: brief, type, tone.
GenerateTemplateRequest = TypedDict(
    'GenerateTemplateRequest',
    {
        'brief': str,
        'type': str,
        'tone': str,
        'language': Optional[str],
        'variables': Optional[list['VariableDeclarationDto']],
        'print_reference': Optional[dict[str, Any]],
        'print_options': Optional['PrintReferenceOptions'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: document, variables, brief, language, attempts.
GenerateTemplateResponse = TypedDict(
    'GenerateTemplateResponse',
    {
        'document': dict[str, Any],
        'variables': list['VariableDeclarationDto'],
        'brief': str,
        'language': str,
        'attempts': int,
        'print_reference': Optional['PrintReferenceResult'],
        'message': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: webhook, recent_attempts.
GetCustomerWebhookResponse = TypedDict(
    'GetCustomerWebhookResponse',
    {
        'webhook': 'CustomerWebhookResponse',
        'recent_attempts': list['WebhookAttemptResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, is_active, notification_category_id, channels, created_at, updated_at.
GetNotificationTypeBySlugResponse = TypedDict(
    'GetNotificationTypeBySlugResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'is_active': bool,
        'notification_category_id': str,
        'channels': list['NotificationTypeChannelResponse'],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


GrantAdminOperatorRequest = TypedDict(
    'GrantAdminOperatorRequest',
    {
        'email': Optional[str],
        'role': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


GrantSectorApprovalRequest = TypedDict(
    'GrantSectorApprovalRequest',
    {
        'sector': Optional[str],
        'evidence': Optional[str],
        'expires_at': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type, id.
ImportActorRef = TypedDict(
    'ImportActorRef',
    {
        'type': str,
        'id': str,
        'label': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: url.
ImportExternalMediaRequest = TypedDict(
    'ImportExternalMediaRequest',
    {
        'url': str,
        'file_name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, contact_list_id, status, total_rows, processed_rows, created_count, updated_count, skipped_count, error_count, has_error_report, record_consent, created_at.
ImportJobResponse = TypedDict(
    'ImportJobResponse',
    {
        'id': str,
        'contact_list_id': str,
        'status': str,
        'file_name': Optional[str],
        'total_rows': int,
        'processed_rows': int,
        'created_count': int,
        'updated_count': int,
        'skipped_count': int,
        'error_count': int,
        'has_error_report': bool,
        'default_category': Optional['NotificationCategoryRef'],
        'imported_by': Optional['ImportActorRef'],
        'failure_reason': Optional[str],
        'record_consent': bool,
        'consent_source': Optional[str],
        'started_at': Optional[str],
        'completed_at': Optional[str],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: contacts_in_quarantine, exempt, max_deliveries_per_hour, window_hours.
ImportQuarantineResponse = TypedDict(
    'ImportQuarantineResponse',
    {
        'contacts_in_quarantine': int,
        'last_batch_releases_at': Optional[str],
        'exempt': bool,
        'max_deliveries_per_hour': int,
        'window_hours': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: version, template, version_data.
ImportTemplateRequest = TypedDict(
    'ImportTemplateRequest',
    {
        'version': str,
        'exported_at': Optional[str],
        'source': Optional['ImportTemplateSource'],
        'template': 'ImportTemplateTemplate',
        'version_data': 'ImportTemplateVersionData',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: template, warnings.
ImportTemplateResponse = TypedDict(
    'ImportTemplateResponse',
    {
        'template': 'TemplateResponse',
        'warnings': list[str],
    },
    total=False,
)


ImportTemplateSource = TypedDict(
    'ImportTemplateSource',
    {
        'organization_id_hash': Optional[str],
        'exported_by_api_key_id_hash': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name.
ImportTemplateTemplate = TypedDict(
    'ImportTemplateTemplate',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'from_address': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject, mjml.
ImportTemplateVersionData = TypedDict(
    'ImportTemplateVersionData',
    {
        'version': Optional[int],
        'subject': str,
        'mjml': str,
        'text_body': Optional[str],
        'document': Optional[dict[str, Any]],
        'variables': Optional[list['VariableDeclarationDto']],
        'blocks': Any,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email, role.
InviteMemberRequest = TypedDict(
    'InviteMemberRequest',
    {
        'email': str,
        'role': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
ListAdminWebhookDeadLettersResponse = TypedDict(
    'ListAdminWebhookDeadLettersResponse',
    {
        'data': list['AdminWebhookDeadLetterItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more.
ListAdminWebhookHealthResponse = TypedDict(
    'ListAdminWebhookHealthResponse',
    {
        'data': list['AdminWebhookHealthItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more, counts.
ListDlqEmailSendResponse = TypedDict(
    'ListDlqEmailSendResponse',
    {
        'data': list['AdminDlqEmailSendItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
        'counts': 'AdminDlqCauseCounts',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data.
ListSegmentsResponse = TypedDict(
    'ListSegmentsResponse',
    {
        'data': list['SegmentResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: rrule, timezone, start_at.
MakeRecurringRequest = TypedDict(
    'MakeRecurringRequest',
    {
        'rrule': str,
        'timezone': str,
        'start_at': str,
        'end_at': Optional[str],
        'max_occurrences': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, url, content_type, format, byte_size, width, height, content_hash, created_at, used_by.
MediaAssetDetailsResponse = TypedDict(
    'MediaAssetDetailsResponse',
    {
        'id': str,
        'url': str,
        'content_type': str,
        'format': str,
        'byte_size': int,
        'width': int,
        'height': int,
        'content_hash': str,
        'file_name': Optional[str],
        'created_at': str,
        'used_by': list['MediaAssetUsage'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, url, content_type, format, byte_size, width, height, content_hash, created_at, usage_count.
MediaAssetListItem = TypedDict(
    'MediaAssetListItem',
    {
        'id': str,
        'url': str,
        'content_type': str,
        'format': str,
        'byte_size': int,
        'width': int,
        'height': int,
        'content_hash': str,
        'file_name': Optional[str],
        'created_at': str,
        'usage_count': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, url, content_type, format, byte_size, width, height, content_hash, created_at.
MediaAssetResponse = TypedDict(
    'MediaAssetResponse',
    {
        'id': str,
        'url': str,
        'content_type': str,
        'format': str,
        'byte_size': int,
        'width': int,
        'height': int,
        'content_hash': str,
        'file_name': Optional[str],
        'created_by_label': Optional[str],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: template_id, template_slug, template_name.
MediaAssetUsage = TypedDict(
    'MediaAssetUsage',
    {
        'template_id': str,
        'template_slug': str,
        'template_name': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email.
MemberInput = TypedDict(
    'MemberInput',
    {
        'email': str,
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name.
NotificationCategoryRef = TypedDict(
    'NotificationCategoryRef',
    {
        'id': str,
        'slug': str,
        'name': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, kind, is_required, default_opt_in, is_system, display_order, subscriber_count, created_at, updated_at.
NotificationCategoryResponse = TypedDict(
    'NotificationCategoryResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'kind': str,
        'is_required': bool,
        'default_opt_in': bool,
        'is_system': bool,
        'display_order': int,
        'unsubscribe_redirect_url': Optional[str],
        'subscriber_count': int,
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, template_id.
NotificationTypeChannelRequest = TypedDict(
    'NotificationTypeChannelRequest',
    {
        'channel': str,
        'template_id': str,
        'whatsapp_phone_number_id': Optional[str],
        'whatsapp_template_publication_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, template_id.
NotificationTypeChannelResponse = TypedDict(
    'NotificationTypeChannelResponse',
    {
        'channel': str,
        'template_id': str,
        'whatsapp_phone_number_id': Optional[str],
        'whatsapp_template_publication_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, is_active, notification_category_id, channels, created_at, updated_at.
NotificationTypeListItem = TypedDict(
    'NotificationTypeListItem',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'is_active': bool,
        'notification_category_id': str,
        'channels': list['NotificationTypeChannelResponse'],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


NotifyLeadsLaunchRequest = TypedDict(
    'NotifyLeadsLaunchRequest',
    {
        'reason': Optional[str],
        'dry_run': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: dry_run, total_leads, queued, already_notified, already_converted, already_member, discarded, invalid_email, lead_status_failures.
NotifyLeadsLaunchResponse = TypedDict(
    'NotifyLeadsLaunchResponse',
    {
        'dry_run': bool,
        'total_leads': int,
        'queued': int,
        'already_notified': int,
        'already_converted': int,
        'already_member': int,
        'discarded': int,
        'invalid_email': int,
        'lead_status_failures': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, lgpd_consent.
OnboardingRequest = TypedDict(
    'OnboardingRequest',
    {
        'name': str,
        'slug': Optional[str],
        'locale': Optional[str],
        'timezone': Optional[str],
        'lgpd_consent': bool,
        'usage_mode': Optional[str],
        'send_mode': Optional[str],
        'monthly_volume': Optional[str],
        'intended_plan': Optional[str],
        'stack': Optional[str],
        'channels_intent': Optional[list[str]],
        'channel_interest': Optional[list[str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, organization_name, summary, containment, data, has_more.
OrganizationAbuseHistoryResponse = TypedDict(
    'OrganizationAbuseHistoryResponse',
    {
        'organization_id': str,
        'organization_name': str,
        'summary': 'AbuseHistorySummary',
        'containment': 'AbuseContainmentState',
        'data': list['AbuseFindingItem'],
        'next_cursor': Optional[str],
        'has_more': bool,
    },
    total=False,
)


OrganizationBriefingRequest = TypedDict(
    'OrganizationBriefingRequest',
    {
        'business': Optional[str],
        'audience': Optional[str],
        'voice': Optional[str],
        'never_say': Optional[str],
    },
    total=False,
)


OrganizationContainmentRequest = TypedDict(
    'OrganizationContainmentRequest',
    {
        'sending_paused': Optional[bool],
        'requires_campaign_approval': Optional[bool],
        'requires_verified_sender_domain': Optional[bool],
        'max_deliveries_per_hour': Optional[int],
        'import_quarantine_exempt': Optional[bool],
        'abuse_finding_id': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, sending_paused, global_paused, requires_campaign_approval, requires_verified_sender_domain, import_quarantine_exempt.
OrganizationContainmentResponse = TypedDict(
    'OrganizationContainmentResponse',
    {
        'organization_id': str,
        'sending_paused': bool,
        'global_paused': bool,
        'requires_campaign_approval': bool,
        'requires_verified_sender_domain': bool,
        'max_deliveries_per_hour': Optional[int],
        'deliveries_in_throttle_window': Optional[int],
        'import_quarantine_exempt': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, require_marketing_double_opt_in.
OrganizationDoubleOptInResponse = TypedDict(
    'OrganizationDoubleOptInResponse',
    {
        'organization_id': str,
        'require_marketing_double_opt_in': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, body, author_label, created_at.
OrganizationNoteItem = TypedDict(
    'OrganizationNoteItem',
    {
        'id': str,
        'organization_id': str,
        'body': str,
        'author_admin_operator_id': Optional[str],
        'author_label': str,
        'created_at': str,
    },
    total=False,
)


OrganizationOverrideRequest = TypedDict(
    'OrganizationOverrideRequest',
    {
        'organization_id': Optional[str],
        'clerk_user_id': Optional[str],
        'max_organizations_per_user': Optional[int],
        'additional_monthly_deliveries': Optional[int],
        'requires_campaign_approval': Optional[bool],
        'sending_suspended': Optional[bool],
        'expires_at': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, tier, rise_locked.
OrganizationReputationTierResponse = TypedDict(
    'OrganizationReputationTierResponse',
    {
        'organization_id': str,
        'tier': int,
        'rise_locked': bool,
        'changed_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: kind, occurred_at, code, source_id.
OrganizationTimelineEntry = TypedDict(
    'OrganizationTimelineEntry',
    {
        'kind': str,
        'occurred_at': str,
        'code': str,
        'detail': Optional[str],
        'actor_label': Optional[str],
        'source_id': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, organization_name, generated_at, truncated, data.
OrganizationTimelineResponse = TypedDict(
    'OrganizationTimelineResponse',
    {
        'organization_id': str,
        'organization_name': str,
        'generated_at': str,
        'truncated': bool,
        'data': list['OrganizationTimelineEntry'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: variant_id.
PickWinnerRequest = TypedDict(
    'PickWinnerRequest',
    {
        'variant_id': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: winner_variant_id, decided_at.
PickWinnerResponse = TypedDict(
    'PickWinnerResponse',
    {
        'winner_variant_id': str,
        'decided_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: message.
PingRequest = TypedDict(
    'PingRequest',
    {
        'message': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: scope, reason.
PreservedScope = TypedDict(
    'PreservedScope',
    {
        'scope': str,
        'reason': str,
    },
    total=False,
)


PreviewCampaignRequest = TypedDict(
    'PreviewCampaignRequest',
    {
        'variables': Optional[dict[str, Any]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject, html, variables.
PreviewCampaignResponse = TypedDict(
    'PreviewCampaignResponse',
    {
        'subject': str,
        'html': str,
        'text': Optional[str],
        'variables': list['PreviewVariableResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, count.
PreviewSegmentResponse = TypedDict(
    'PreviewSegmentResponse',
    {
        'data': list['SegmentRecipientItem'],
        'count': int,
    },
    total=False,
)


PreviewTemplateRequest = TypedDict(
    'PreviewTemplateRequest',
    {
        'variables': Optional[dict[str, Any]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject, html.
PreviewTemplateResponse = TypedDict(
    'PreviewTemplateResponse',
    {
        'subject': str,
        'html': str,
        'text': Optional[str],
        'version': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, origin.
PreviewVariableResponse = TypedDict(
    'PreviewVariableResponse',
    {
        'name': str,
        'value': Optional[str],
        'origin': str,
        'source': Optional[str],
        'key': Optional[str],
    },
    total=False,
)


PrintReferenceOptions = TypedDict(
    'PrintReferenceOptions',
    {
        'structure': bool,
        'tone': bool,
        'palette': bool,
        'exact_text': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: status.
PrintReferenceResult = TypedDict(
    'PrintReferenceResult',
    {
        'status': str,
        'analysis': Optional[dict[str, Any]],
        'message': Optional[str],
    },
    total=False,
)


# Erro no formato Problem Details (RFC 9457). Além dos campos da RFC, a API acrescenta extensões em snake_case; `trace_id` vem em todo erro e identifica a requisição no suporte.
ProblemDetails = TypedDict(
    'ProblemDetails',
    {
        'type': Optional[str],
        'title': Optional[str],
        'status': Optional[int],
        'detail': Optional[str],
        'instance': Optional[str],
        'trace_id': str,
        'errors': Union[dict[str, list[str]], list[dict[str, Any]]],
        'variable_errors': list[dict[str, Any]],
        'error': str,
    },
    total=False,
)


PublishTemplateRequest = TypedDict(
    'PublishTemplateRequest',
    {
        'change_summary': Optional[str],
        'variables': Optional[list['VariableDeclarationDto']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: whatsapp_business_account_id, external_name.
PublishWhatsAppTemplateRequest = TypedDict(
    'PublishWhatsAppTemplateRequest',
    {
        'whatsapp_business_account_id': str,
        'external_name': str,
    },
    total=False,
)


ReactivateOrganizationRequest = TypedDict(
    'ReactivateOrganizationRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


RecheckAdminSenderDomainRequest = TypedDict(
    'RecheckAdminSenderDomainRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, channel, masked_value, is_primary, status.
RecipientContactPointResponse = TypedDict(
    'RecipientContactPointResponse',
    {
        'id': str,
        'channel': str,
        'masked_value': str,
        'is_primary': bool,
        'status': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: campaign_id, campaign_name, eligibility, open_count, click_count.
RecipientDataCampaign = TypedDict(
    'RecipientDataCampaign',
    {
        'campaign_id': str,
        'campaign_name': str,
        'eligibility': str,
        'eligibility_reason': Optional[str],
        'dispatched_at': Optional[str],
        'delivered_at': Optional[str],
        'bounced_at': Optional[str],
        'complained_at': Optional[str],
        'first_opened_at': Optional[str],
        'open_count': int,
        'first_clicked_at': Optional[str],
        'click_count': int,
        'unsubscribed_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, mode, status, subject, from_address, rendered_html, created_at, events.
RecipientDataDelivery = TypedDict(
    'RecipientDataDelivery',
    {
        'id': str,
        'mode': str,
        'status': str,
        'subject': str,
        'from_address': str,
        'from_name': Optional[str],
        'rendered_html': str,
        'rendered_text': Optional[str],
        'created_at': str,
        'sent_at': Optional[str],
        'events': list['RecipientDataDeliveryEvent'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type, occurred_at.
RecipientDataDeliveryEvent = TypedDict(
    'RecipientDataDeliveryEvent',
    {
        'type': str,
        'occurred_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: total_sent, total_delivered, total_bounced, total_complained, total_opens, total_clicks, total_unsubscribed.
RecipientDataEngagement = TypedDict(
    'RecipientDataEngagement',
    {
        'total_sent': int,
        'total_delivered': int,
        'total_bounced': int,
        'total_complained': int,
        'total_opens': int,
        'total_clicks': int,
        'total_unsubscribed': int,
        'first_sent_at': Optional[str],
        'last_sent_at': Optional[str],
        'last_open_at': Optional[str],
        'last_click_at': Optional[str],
        'last_engagement_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient, lists, preferences, campaigns, deliveries, exported_at.
RecipientDataExportResponse = TypedDict(
    'RecipientDataExportResponse',
    {
        'recipient': 'RecipientDataProfile',
        'lists': list['RecipientDataListMembership'],
        'preferences': list['RecipientDataPreference'],
        'engagement': Optional['RecipientDataEngagement'],
        'campaigns': list['RecipientDataCampaign'],
        'deliveries': list['RecipientDataDelivery'],
        'exported_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: list_id, list_name, added_at, added_source.
RecipientDataListMembership = TypedDict(
    'RecipientDataListMembership',
    {
        'list_id': str,
        'list_name': str,
        'added_at': str,
        'added_source': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: category_id, category_name, status, consent_evidence, last_changed_at.
RecipientDataPreference = TypedDict(
    'RecipientDataPreference',
    {
        'category_id': str,
        'category_name': str,
        'status': str,
        'consent_granted_at': Optional[str],
        'consent_source': Optional[str],
        'consent_ip': Optional[str],
        'consent_user_agent': Optional[str],
        'consent_evidence': dict[str, str],
        'opted_out_at': Optional[str],
        'opted_out_reason': Optional[str],
        'opted_out_source': Optional[str],
        'last_changed_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, metadata, created_at, updated_at.
RecipientDataProfile = TypedDict(
    'RecipientDataProfile',
    {
        'id': str,
        'email': Optional[str],
        'name': Optional[str],
        'metadata': dict[str, str],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: total_opens, total_clicks.
RecipientEngagementSummary = TypedDict(
    'RecipientEngagementSummary',
    {
        'last_sent_at': Optional[str],
        'last_open_at': Optional[str],
        'last_click_at': Optional[str],
        'last_engagement_at': Optional[str],
        'total_opens': int,
        'total_clicks': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, reason, source, is_irrevocable_by_admin, created_at.
RecipientGlobalSuppressionResponse = TypedDict(
    'RecipientGlobalSuppressionResponse',
    {
        'channel': str,
        'reason': str,
        'source': str,
        'is_irrevocable_by_admin': bool,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, list_ids, created_at.
RecipientListItem = TypedDict(
    'RecipientListItem',
    {
        'id': str,
        'email': Optional[str],
        'name': Optional[str],
        'list_ids': list[str],
        'engagement': Optional['RecipientEngagementSummary'],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: sent_count, sends_remaining, can_resend_now.
RecipientPreferenceConfirmationResponse = TypedDict(
    'RecipientPreferenceConfirmationResponse',
    {
        'sent_count': int,
        'sends_remaining': int,
        'can_resend_now': bool,
        'last_sent_at': Optional[str],
        'next_allowed_at': Optional[str],
        'blocked_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: category_id, channel, category_slug, category_name, kind, is_required, is_explicit, status.
RecipientPreferenceResponse = TypedDict(
    'RecipientPreferenceResponse',
    {
        'category_id': str,
        'channel': str,
        'category_slug': str,
        'category_name': str,
        'category_description': Optional[str],
        'kind': str,
        'is_required': bool,
        'is_explicit': bool,
        'status': str,
        'consent_source': Optional[str],
        'consent_granted_at': Optional[str],
        'opted_out_at': Optional[str],
        'opted_out_source': Optional[str],
        'last_changed_at': Optional[str],
        'confirmation': Optional['RecipientPreferenceConfirmationResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, has_more, global_suppressions.
RecipientPreferencesResponse = TypedDict(
    'RecipientPreferencesResponse',
    {
        'data': list['RecipientPreferenceResponse'],
        'next_cursor': Optional[str],
        'has_more': bool,
        'global_suppressions': list['RecipientGlobalSuppressionResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, contact_points, list_ids, created_at, updated_at, pii_masked.
RecipientResponse = TypedDict(
    'RecipientResponse',
    {
        'id': str,
        'email': Optional[str],
        'external_id': Optional[str],
        'name': Optional[str],
        'contact_points': list['RecipientContactPointResponse'],
        'list_ids': list[str],
        'engagement': Optional['RecipientEngagementSummary'],
        'created_at': str,
        'updated_at': str,
        'pii_masked': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: connection_id, period_start, period_end, source_reference.
ReconcileWhatsAppBillingRequest = TypedDict(
    'ReconcileWhatsAppBillingRequest',
    {
        'connection_id': str,
        'period_start': str,
        'period_end': str,
        'source_reference': str,
        'client_amount_minor': Optional[int],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: document, instruction.
RefineDocumentRequest = TypedDict(
    'RefineDocumentRequest',
    {
        'document': dict[str, Any],
        'instruction': str,
        'variables': Optional[list['VariableDeclarationDto']],
        'history': Optional[list['RefineMessageDto']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: document, message, changes.
RefineDocumentResponse = TypedDict(
    'RefineDocumentResponse',
    {
        'document': dict[str, Any],
        'message': str,
        'changes': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: role, content.
RefineMessageDto = TypedDict(
    'RefineMessageDto',
    {
        'role': str,
        'content': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: feature.
RegisterFeatureInterestRequest = TypedDict(
    'RegisterFeatureInterestRequest',
    {
        'feature': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: reason.
RejectCampaignRequest = TypedDict(
    'RejectCampaignRequest',
    {
        'reason': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: replayed, limit.
ReplayFailedResponse = TypedDict(
    'ReplayFailedResponse',
    {
        'replayed': int,
        'limit': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: sent, delivered, bounces, complaints, rejects, suppressions, bounce_rate, complaint_rate.
ReputationCounts = TypedDict(
    'ReputationCounts',
    {
        'sent': int,
        'delivered': int,
        'bounces': int,
        'complaints': int,
        'rejects': int,
        'suppressions': int,
        'bounce_rate': float,
        'complaint_rate': float,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, organization_name, counts, bounce_alert, complaint_alert.
ReputationOrganization = TypedDict(
    'ReputationOrganization',
    {
        'organization_id': str,
        'organization_name': str,
        'counts': 'ReputationCounts',
        'bounce_alert': bool,
        'complaint_alert': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: since, until, aggregate, organizations, bounce_alert_threshold_percent, complaint_alert_threshold_percent, data_is_pii_minimized.
ReputationResponse = TypedDict(
    'ReputationResponse',
    {
        'since': str,
        'until': str,
        'aggregate': 'ReputationCounts',
        'organizations': list['ReputationOrganization'],
        'bounce_alert_threshold_percent': float,
        'complaint_alert_threshold_percent': float,
        'data_is_pii_minimized': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, from_tier, to_tier, source, reason, created_at.
ReputationTierChangeResponse = TypedDict(
    'ReputationTierChangeResponse',
    {
        'id': str,
        'from_tier': int,
        'to_tier': int,
        'source': str,
        'reason': str,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: next_tier, accumulated_deliveries, required_deliveries, window_campaigns, bounce_rate_percent, complaint_rate_percent, bounce_rate_limit_percent, complaint_rate_limit_percent.
ReputationTierProgressResponse = TypedDict(
    'ReputationTierProgressResponse',
    {
        'next_tier': int,
        'next_tier_limit': Optional[int],
        'accumulated_deliveries': int,
        'required_deliveries': int,
        'next_rise_not_before': Optional[str],
        'window_campaigns': int,
        'bounce_rate_percent': float,
        'complaint_rate_percent': float,
        'bounce_rate_limit_percent': float,
        'complaint_rate_limit_percent': float,
        'hold_reason': Optional[str],
        'blocking_campaign_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: tier, marketing_used, plan_limit, rise_locked, history.
ReputationTierResponse = TypedDict(
    'ReputationTierResponse',
    {
        'tier': int,
        'marketing_limit': Optional[int],
        'marketing_used': int,
        'plan_limit': int,
        'source': Optional[str],
        'changed_at': Optional[str],
        'rise_locked': bool,
        'progress': Optional['ReputationTierProgressResponse'],
        'history': list['ReputationTierChangeResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email.
RequestRecipientVerificationRequest = TypedDict(
    'RequestRecipientVerificationRequest',
    {
        'email': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email, verification_status.
RequestRecipientVerificationResponse = TypedDict(
    'RequestRecipientVerificationResponse',
    {
        'email': str,
        'verification_status': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: confirmation_sent_count.
ResendConsentConfirmationResponse = TypedDict(
    'ResendConsentConfirmationResponse',
    {
        'confirmation_sent_count': int,
        'next_allowed_at': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email.
ResendDeliveryRecipientOverride = TypedDict(
    'ResendDeliveryRecipientOverride',
    {
        'email': str,
        'name': Optional[str],
    },
    total=False,
)


ResendDeliveryRequest = TypedDict(
    'ResendDeliveryRequest',
    {
        'override_recipient': Optional['ResendDeliveryRecipientOverride'],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: delivery_id, original_delivery_id, status.
ResendDeliveryResponse = TypedDict(
    'ResendDeliveryResponse',
    {
        'delivery_id': str,
        'original_delivery_id': str,
        'status': str,
        'blocked_reason': Optional[str],
    },
    total=False,
)


RestoreTemplateVersionRequest = TypedDict(
    'RestoreTemplateVersionRequest',
    {
        'change_summary': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: version, restored_from_version, warnings.
RestoreTemplateVersionResponse = TypedDict(
    'RestoreTemplateVersionResponse',
    {
        'version': 'TemplateVersionResponse',
        'restored_from_version': int,
        'warnings': list['RestoreWarning'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: code, message.
RestoreWarning = TypedDict(
    'RestoreWarning',
    {
        'code': str,
        'message': str,
        'details': Optional[dict[str, Any]],
    },
    total=False,
)


RevokeAdminOperatorRequest = TypedDict(
    'RevokeAdminOperatorRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


RevokeSectorApprovalRequest = TypedDict(
    'RevokeSectorApprovalRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: send_at.
ScheduleCampaignRequest = TypedDict(
    'ScheduleCampaignRequest',
    {
        'send_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, organization_id, sector, state, evidence, approved_at, approved_by_label.
SectorApprovalItem = TypedDict(
    'SectorApprovalItem',
    {
        'id': str,
        'organization_id': str,
        'sector': str,
        'state': str,
        'evidence': str,
        'approved_at': str,
        'approved_by_admin_operator_id': Optional[str],
        'approved_by_label': str,
        'expires_at': Optional[str],
        'revoked_at': Optional[str],
        'revoked_by_label': Optional[str],
        'revocation_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data, sectors.
SectorApprovalsResponse = TypedDict(
    'SectorApprovalsResponse',
    {
        'data': list['SectorApprovalItem'],
        'sectors': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id.
SegmentRecipientItem = TypedDict(
    'SegmentRecipientItem',
    {
        'id': str,
        'email': Optional[str],
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, base_source, definition, created_at, updated_at.
SegmentResponse = TypedDict(
    'SegmentResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'base_source': str,
        'base_contact_list_id': Optional[str],
        'definition': Any,
        'is_valid': Optional[bool],
        'estimated_count': Optional[int],
        'last_computed_at': Optional[str],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: address.
SendEmailAddressDto = TypedDict(
    'SendEmailAddressDto',
    {
        'address': str,
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email.
SendEmailRecipientDto = TypedDict(
    'SendEmailRecipientDto',
    {
        'email': str,
        'name': Optional[str],
    },
    total=False,
)


SendEmailRequest = TypedDict(
    'SendEmailRequest',
    {
        'template': Optional['SendEmailTemplateRef'],
        'recipient': Optional['SendEmailRecipientDto'],
        'variables': Optional[dict[str, Any]],
        'subject': Optional[str],
        'from': Optional['SendEmailAddressDto'],
        'to': Optional['SendEmailAddressDto'],
        'html': Optional[str],
        'text': Optional[str],
        'headers': Optional[dict[str, str]],
        'category': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: delivery_id, status.
SendEmailResponse = TypedDict(
    'SendEmailResponse',
    {
        'delivery_id': str,
        'status': str,
        'blocked_reason': Optional[str],
    },
    total=False,
)


SendEmailTemplateRef = TypedDict(
    'SendEmailTemplateRef',
    {
        'id': Optional[str],
        'slug': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: paused, updated_at, can_edit.
SendPauseResponse = TypedDict(
    'SendPauseResponse',
    {
        'paused': bool,
        'reason': Optional[str],
        'paused_at': Optional[str],
        'paused_by_admin_operator_id': Optional[str],
        'resumed_at': Optional[str],
        'resumed_by_admin_operator_id': Optional[str],
        'updated_at': str,
        'can_edit': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient, template.
SendWhatsAppMessageRequest = TypedDict(
    'SendWhatsAppMessageRequest',
    {
        'phone_number_id': Optional[str],
        'recipient': 'SendWhatsAppRecipient',
        'template': 'SendWhatsAppTemplate',
        'variables': Optional[dict[str, Any]],
        'metadata': Optional[dict[str, str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: publication_id, phone, parameters.
SendWhatsAppRealTestRequest = TypedDict(
    'SendWhatsAppRealTestRequest',
    {
        'publication_id': str,
        'phone': str,
        'parameters': dict[str, str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: phone.
SendWhatsAppRecipient = TypedDict(
    'SendWhatsAppRecipient',
    {
        'external_id': Optional[str],
        'phone': str,
        'name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: publication_id, phone, outcome.
SendWhatsAppSandboxMessageRequest = TypedDict(
    'SendWhatsAppSandboxMessageRequest',
    {
        'publication_id': str,
        'phone': str,
        'outcome': str,
        'parameters': Optional[dict[str, str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id.
SendWhatsAppTemplate = TypedDict(
    'SendWhatsAppTemplate',
    {
        'id': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, domain, status, managed, failed_check_count, deliveries_last_24h, dkim, dns_records, identities, created_at, updated_at.
SenderDomainDetailResponse = TypedDict(
    'SenderDomainDetailResponse',
    {
        'id': str,
        'domain': str,
        'nickname': Optional[str],
        'status': str,
        'managed': bool,
        'verified_at': Optional[str],
        'last_checked_at': Optional[str],
        'failed_check_count': int,
        'last_check_error': Optional[str],
        'deliveries_last_24h': int,
        'dkim': 'DkimStatusResponse',
        'spf': Optional['DnsCheckBlockResponse'],
        'dmarc': Optional['DnsCheckBlockResponse'],
        'mx': Optional['DnsCheckBlockResponse'],
        'dns_records': list['DnsRecordResponse'],
        'identities': 'SenderIdentityQuotaResponse',
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, domain, status, managed, created_at, deliveries_last_24h.
SenderDomainListItem = TypedDict(
    'SenderDomainListItem',
    {
        'id': str,
        'domain': str,
        'nickname': Optional[str],
        'status': str,
        'managed': bool,
        'verified_at': Optional[str],
        'last_checked_at': Optional[str],
        'created_at': str,
        'deliveries_last_24h': int,
        'spf': Optional['DnsCheckBlockResponse'],
        'dmarc': Optional['DnsCheckBlockResponse'],
        'mx': Optional['DnsCheckBlockResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: target_organization_id.
SenderDomainTransferRequest = TypedDict(
    'SenderDomainTransferRequest',
    {
        'target_organization_id': str,
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: used, limit.
SenderIdentityQuotaResponse = TypedDict(
    'SenderIdentityQuotaResponse',
    {
        'used': int,
        'limit': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, sender_domain_id, domain, local_part, address, is_default, source, domain_status, domain_managed, created_at.
SenderIdentityResponse = TypedDict(
    'SenderIdentityResponse',
    {
        'id': str,
        'sender_domain_id': str,
        'domain': str,
        'local_part': str,
        'address': str,
        'display_name': Optional[str],
        'reply_to': Optional[str],
        'is_default': bool,
        'source': str,
        'domain_status': str,
        'domain_managed': bool,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: approved, sender_domains, use_cases, expected_monthly_volume, responsible.
SesApprovalRequest = TypedDict(
    'SesApprovalRequest',
    {
        'approved': bool,
        'sender_domains': list[str],
        'use_cases': list[str],
        'expected_monthly_volume': str,
        'responsible': str,
        'decision_notes': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id, status, sender_domains, use_cases, expected_monthly_volume, responsible.
SesApprovalResponse = TypedDict(
    'SesApprovalResponse',
    {
        'organization_id': str,
        'status': str,
        'sender_domains': list[str],
        'use_cases': list[str],
        'expected_monthly_volume': str,
        'responsible': str,
        'decided_at': Optional[str],
        'decision_notes': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: organization_id.
SetActiveOrganizationRequest = TypedDict(
    'SetActiveOrganizationRequest',
    {
        'organization_id': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: developer_mode.
SetDeveloperModeRequest = TypedDict(
    'SetDeveloperModeRequest',
    {
        'developer_mode': bool,
    },
    total=False,
)


SetOrganizationDoubleOptInRequest = TypedDict(
    'SetOrganizationDoubleOptInRequest',
    {
        'enabled': Optional[bool],
        'reason': Optional[str],
    },
    total=False,
)


SetOrganizationReputationTierRequest = TypedDict(
    'SetOrganizationReputationTierRequest',
    {
        'tier': Optional[int],
        'reason': Optional[str],
    },
    total=False,
)


SetReputationTierRiseLockRequest = TypedDict(
    'SetReputationTierRiseLockRequest',
    {
        'locked': Optional[bool],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: paused.
SetSendPauseRequest = TypedDict(
    'SetSendPauseRequest',
    {
        'paused': bool,
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: provider.
StartWhatsAppSetupRequest = TypedDict(
    'StartWhatsAppSetupRequest',
    {
        'provider': str,
        'ownership_mode': str,
        'billing_mode': str,
        'connection_mode': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, email, reason, source, created_at.
SuppressionResponse = TypedDict(
    'SuppressionResponse',
    {
        'id': str,
        'email': str,
        'reason': str,
        'source': str,
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: kind, category, block_type, matched_heuristically, properties.
TemplateBlockChange = TypedDict(
    'TemplateBlockChange',
    {
        'kind': str,
        'category': str,
        'block_type': str,
        'from_block_id': Optional[str],
        'to_block_id': Optional[str],
        'from_position': Optional[int],
        'to_position': Optional[int],
        'label': Optional[str],
        'matched_heuristically': bool,
        'properties': list['TemplatePropertyChange'],
        'text': Optional['TemplateWordDiff'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: changed, truncated, blocks.
TemplateDocumentDiff = TypedDict(
    'TemplateDocumentDiff',
    {
        'changed': bool,
        'truncated': bool,
        'blocks': list['TemplateBlockChange'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: version, exported_at, source, template, version_data.
TemplateExportEnvelope = TypedDict(
    'TemplateExportEnvelope',
    {
        'version': str,
        'exported_at': str,
        'source': 'TemplateExportSource',
        'template': 'TemplateExportTemplate',
        'version_data': 'TemplateExportVersionData',
    },
    total=False,
)


TemplateExportSource = TypedDict(
    'TemplateExportSource',
    {
        'organization_id_hash': Optional[str],
        'exported_by_api_key_id_hash': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: slug, name.
TemplateExportTemplate = TypedDict(
    'TemplateExportTemplate',
    {
        'slug': str,
        'name': str,
        'description': Optional[str],
        'from_address': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: subject, mjml, variables, blocks.
TemplateExportVersionData = TypedDict(
    'TemplateExportVersionData',
    {
        'version': Optional[int],
        'subject': str,
        'mjml': str,
        'text_body': Optional[str],
        'document': Optional[dict[str, Any]],
        'variables': list['VariableDeclarationDto'],
        'blocks': Any,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: changed.
TemplateFieldDiff = TypedDict(
    'TemplateFieldDiff',
    {
        'from': Optional[str],
        'to': Optional[str],
        'changed': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, has_draft, created_at, updated_at.
TemplateListItem = TypedDict(
    'TemplateListItem',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'from_address': Optional[str],
        'active_version_number': Optional[int],
        'has_draft': bool,
        'archived_at': Optional[str],
        'created_at': str,
        'updated_at': str,
        'channel': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, category.
TemplatePropertyChange = TypedDict(
    'TemplatePropertyChange',
    {
        'name': str,
        'category': str,
        'from': Optional[str],
        'to': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, kind, has_draft, created_at, updated_at.
TemplateResponse = TypedDict(
    'TemplateResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'from_address': Optional[str],
        'kind': str,
        'archived_at': Optional[str],
        'active_version': Optional['TemplateVersionResponse'],
        'has_draft': bool,
        'draft': Optional['TemplateVersionResponse'],
        'versions': Optional[list['TemplateVersionResponse']],
        'warnings': Optional[list['TemplateWarning']],
        'created_at': str,
        'updated_at': str,
        'channel': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: changed, truncated.
TemplateTextDiff = TypedDict(
    'TemplateTextDiff',
    {
        'changed': bool,
        'diff': Optional[str],
        'truncated': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: kind, text.
TemplateTextSegment = TypedDict(
    'TemplateTextSegment',
    {
        'kind': str,
        'text': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: changed, added, removed, modified.
TemplateVariablesDiff = TypedDict(
    'TemplateVariablesDiff',
    {
        'changed': bool,
        'added': list[str],
        'removed': list[str],
        'modified': list[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, status, kind, subject, body, html_body, variables, is_active, created_at.
TemplateVersionResponse = TypedDict(
    'TemplateVersionResponse',
    {
        'id': str,
        'version': Optional[int],
        'status': str,
        'kind': str,
        'subject': str,
        'preheader': Optional[str],
        'body': str,
        'html_body': str,
        'text_body': Optional[str],
        'document': Optional[dict[str, Any]],
        'variables': list['VariableDeclarationDto'],
        'created_by_api_key_id': Optional[str],
        'is_active': bool,
        'change_summary': Optional[str],
        'published_at': Optional[str],
        'published_by_api_key_id': Optional[str],
        'restored_from_version': Optional[int],
        'created_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: field, code, message.
TemplateWarning = TypedDict(
    'TemplateWarning',
    {
        'field': str,
        'code': str,
        'message': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: segments.
TemplateWordDiff = TypedDict(
    'TemplateWordDiff',
    {
        'segments': list['TemplateTextSegment'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: test_emails.
TestCampaignRequest = TypedDict(
    'TestCampaignRequest',
    {
        'test_emails': list[str],
    },
    total=False,
)


TestEnvironmentBackfillRequest = TypedDict(
    'TestEnvironmentBackfillRequest',
    {
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: domain, sender_domain_id, suggested_from, provider_sandbox, allowed_recipients.
TestEnvironmentResponse = TypedDict(
    'TestEnvironmentResponse',
    {
        'domain': str,
        'sender_domain_id': str,
        'suggested_from': str,
        'provider_sandbox': bool,
        'allowed_recipients': list['AllowedTestRecipientResponse'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: message.
TestWebhookResponse = TypedDict(
    'TestWebhookResponse',
    {
        'message': str,
    },
    total=False,
)


TrackingDomainRequest = TypedDict(
    'TrackingDomainRequest',
    {
        'domain': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: domain, cname, status.
TrackingDomainResponse = TypedDict(
    'TrackingDomainResponse',
    {
        'domain': str,
        'cname': str,
        'status': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: to_clerk_user_id.
TransferOwnershipRequest = TypedDict(
    'TransferOwnershipRequest',
    {
        'to_clerk_user_id': str,
        'leave_after_transfer': bool,
    },
    total=False,
)


TriageAbuseFindingRequest = TypedDict(
    'TriageAbuseFindingRequest',
    {
        'status': Optional[str],
        'notes': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: reason.
TrialDomainReleaseRequest = TypedDict(
    'TrialDomainReleaseRequest',
    {
        'reason': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, status.
TriggerDeliveryResult = TypedDict(
    'TriggerDeliveryResult',
    {
        'channel': str,
        'delivery_id': Optional[str],
        'status': str,
        'reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: recipient.
TriggerNotificationRequest = TypedDict(
    'TriggerNotificationRequest',
    {
        'recipient': 'TriggerRecipientDto',
        'variables': Optional[dict[str, Any]],
        'metadata': Optional[dict[str, str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: trigger_id, deliveries.
TriggerNotificationResponse = TypedDict(
    'TriggerNotificationResponse',
    {
        'trigger_id': str,
        'deliveries': list['TriggerDeliveryResult'],
    },
    total=False,
)


TriggerRecipientDto = TypedDict(
    'TriggerRecipientDto',
    {
        'email': Optional[str],
        'name': Optional[str],
        'phone': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name.
UpdateCampaignRequest = TypedDict(
    'UpdateCampaignRequest',
    {
        'name': str,
        'description': Optional[str],
        'notification_category_id': Optional[str],
        'audience_kind': Optional[str],
        'audience_id': Optional[str],
        'from_address': Optional[str],
        'from_name': Optional[str],
        'reply_to': Optional[str],
        'subject_template': Optional[str],
        'preheader': Optional[str],
        'template_id': Optional[str],
        'schedule_kind': Optional[str],
        'scheduled_at': Optional[str],
        'channels': Optional[list['CampaignChannelRequest']],
        'variable_bindings': Optional[dict[str, 'VariableBindingRequest']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name.
UpdateContactListRequest = TypedDict(
    'UpdateContactListRequest',
    {
        'name': str,
        'description': Optional[str],
        'default_category_id': Optional[str],
    },
    total=False,
)


UpdateCustomerWebhookRequest = TypedDict(
    'UpdateCustomerWebhookRequest',
    {
        'url': Optional[str],
        'events': Optional[list[str]],
        'is_active': Optional[bool],
        'description': Optional[str],
    },
    total=False,
)


UpdateDataSubjectRequest = TypedDict(
    'UpdateDataSubjectRequest',
    {
        'notes': Optional[str],
        'reason': Optional[str],
    },
    total=False,
)


UpdateNotificationCategoryRequest = TypedDict(
    'UpdateNotificationCategoryRequest',
    {
        'name': Optional[str],
        'description': Optional[str],
        'default_opt_in': Optional[bool],
        'display_order': Optional[int],
        'unsubscribe_redirect_url': Optional[str],
    },
    total=False,
)


UpdateNotificationTypeRequest = TypedDict(
    'UpdateNotificationTypeRequest',
    {
        'name': Optional[str],
        'description': Optional[str],
        'is_active': Optional[bool],
        'notification_category_id': Optional[str],
        'channels': Optional[list['NotificationTypeChannelRequest']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, slug, name, is_active, notification_category_id, channels, created_at, updated_at.
UpdateNotificationTypeResponse = TypedDict(
    'UpdateNotificationTypeResponse',
    {
        'id': str,
        'slug': str,
        'name': str,
        'description': Optional[str],
        'is_active': bool,
        'notification_category_id': str,
        'channels': list['NotificationTypeChannelResponse'],
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


UpdateOrganizationRequest = TypedDict(
    'UpdateOrganizationRequest',
    {
        'name': Optional[str],
        'slug': Optional[str],
        'billing_email': Optional[str],
        'timezone': Optional[str],
        'locale': Optional[str],
        'default_sender_email': Optional[str],
        'default_api_version': Optional[str],
        'unsubscribe_return_url': Optional[str],
        'unsubscribe_page_mode': Optional[str],
        'intended_plan': Optional[str],
        'usage_mode': Optional[str],
        'send_mode': Optional[str],
        'brand_theme': Optional[dict[str, str]],
        'brand_profile': Optional[dict[str, str]],
        'briefing': Optional['OrganizationBriefingRequest'],
        'monthly_volume': Optional[str],
        'stack': Optional[str],
        'channels_intent': Optional[list[str]],
        'channel_interest': Optional[list[str]],
        'require_marketing_double_opt_in': Optional[bool],
    },
    total=False,
)


UpdateProfileRequest = TypedDict(
    'UpdateProfileRequest',
    {
        'first_name': Optional[str],
        'last_name': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: suppressed.
UpdateRecipientGlobalSuppressionRequest = TypedDict(
    'UpdateRecipientGlobalSuppressionRequest',
    {
        'suppressed': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: channel, suppressed.
UpdateRecipientGlobalSuppressionResponse = TypedDict(
    'UpdateRecipientGlobalSuppressionResponse',
    {
        'channel': str,
        'suppressed': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: status.
UpdateRecipientPreferenceRequest = TypedDict(
    'UpdateRecipientPreferenceRequest',
    {
        'status': str,
        'channel': Optional[str],
    },
    total=False,
)


UpdateSegmentRequest = TypedDict(
    'UpdateSegmentRequest',
    {
        'name': Optional[str],
        'description': Optional[str],
        'definition': Any,
        'base_source': Optional[str],
        'base_contact_list_id': Optional[str],
    },
    total=False,
)


UpdateSenderDomainRequest = TypedDict(
    'UpdateSenderDomainRequest',
    {
        'nickname': Optional[str],
    },
    total=False,
)


UpdateSenderIdentityRequest = TypedDict(
    'UpdateSenderIdentityRequest',
    {
        'display_name': Optional[str],
        'reply_to': Optional[str],
    },
    total=False,
)


UpdateTemplateRequest = TypedDict(
    'UpdateTemplateRequest',
    {
        'name': Optional[str],
        'description': Optional[str],
        'from_address': Optional[str],
        'subject': Optional[str],
        'body': Optional[str],
        'text_body': Optional[str],
        'document': Optional[dict[str, Any]],
        'variables': Optional[list['VariableDeclarationDto']],
        'set_active': Optional[bool],
        'expected_updated_at': Optional[str],
    },
    total=False,
)


UpdateVariantRequest = TypedDict(
    'UpdateVariantRequest',
    {
        'name': Optional[str],
        'weight': Optional[int],
        'subject_template': Optional[str],
        'template_version_id': Optional[str],
        'from_name': Optional[str],
        'preheader': Optional[str],
    },
    total=False,
)


UpdateWhatsAppBusinessProfileRequest = TypedDict(
    'UpdateWhatsAppBusinessProfileRequest',
    {
        'about': Optional[str],
        'description': Optional[str],
        'address': Optional[str],
        'email': Optional[str],
        'website': Optional[str],
        'website_secondary': Optional[str],
        'vertical': Optional[str],
        'profile_picture_media_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: quantity.
UpdateWhatsAppNumberAddOnRequest = TypedDict(
    'UpdateWhatsAppNumberAddOnRequest',
    {
        'quantity': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: category, components.
UpdateWhatsAppTemplateRequest = TypedDict(
    'UpdateWhatsAppTemplateRequest',
    {
        'name': Optional[str],
        'category': str,
        'language': Optional[str],
        'components': list['WhatsAppTemplateComponentDto'],
        'variable_examples': Optional[dict[str, str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: attribute_key, attribute_type.
UpsertContactAttributeRequest = TypedDict(
    'UpsertContactAttributeRequest',
    {
        'attribute_key': str,
        'attribute_type': str,
        'label': Optional[str],
        'is_active': Optional[bool],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email.
ValidateEmailRequest = TypedDict(
    'ValidateEmailRequest',
    {
        'email': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: email, result.
ValidateEmailResponse = TypedDict(
    'ValidateEmailResponse',
    {
        'email': str,
        'result': str,
        'reason': Optional[str],
        'suggestion': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: url.
ValidateExternalMediaUrlRequest = TypedDict(
    'ValidateExternalMediaUrlRequest',
    {
        'url': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: definition.
ValidateSegmentRequest = TypedDict(
    'ValidateSegmentRequest',
    {
        'definition': Any,
        'base_source': Optional[str],
        'base_contact_list_id': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: is_valid, preview_timed_out, sample.
ValidateSegmentResponse = TypedDict(
    'ValidateSegmentResponse',
    {
        'is_valid': bool,
        'warning': Optional[str],
        'estimated_rows': Optional[int],
        'preview_timed_out': bool,
        'sample': list['SegmentRecipientItem'],
    },
    total=False,
)


VariableBindingRequest = TypedDict(
    'VariableBindingRequest',
    {
        'source': Optional[str],
        'key': Optional[str],
        'origin': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: source, key, origin.
VariableBindingResponse = TypedDict(
    'VariableBindingResponse',
    {
        'source': str,
        'key': str,
        'origin': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: name, type, required.
VariableDeclarationDto = TypedDict(
    'VariableDeclarationDto',
    {
        'name': str,
        'type': str,
        'required': bool,
        'ui_subtype': Optional[str],
        'example': Any,
        'item_schema': Optional[list['VariableDeclarationDto']],
        'fallback': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, campaign_id, key, name, weight, is_control, is_winner, sent, delivered, unique_opens, unique_clicks, open_rate, click_rate, created_at, updated_at.
VariantResponse = TypedDict(
    'VariantResponse',
    {
        'id': str,
        'campaign_id': str,
        'key': str,
        'name': str,
        'weight': int,
        'is_control': bool,
        'is_winner': bool,
        'subject_template': Optional[str],
        'template_version_id': Optional[str],
        'from_name': Optional[str],
        'preheader': Optional[str],
        'sent': int,
        'delivered': int,
        'unique_opens': int,
        'unique_clicks': int,
        'open_rate': float,
        'click_rate': float,
        'created_at': str,
        'updated_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, key, name, weight, is_control, is_winner, sent, delivered, unique_opens, unique_clicks, open_rate, click_rate.
VariantResultItem = TypedDict(
    'VariantResultItem',
    {
        'id': str,
        'key': str,
        'name': str,
        'weight': int,
        'is_control': bool,
        'is_winner': bool,
        'sent': int,
        'delivered': int,
        'unique_opens': int,
        'unique_clicks': int,
        'open_rate': float,
        'click_rate': float,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, customer_webhook_id, event_type, attempt_number, response_headers, latency_ms, succeeded, attempted_at.
WebhookAttemptResponse = TypedDict(
    'WebhookAttemptResponse',
    {
        'id': str,
        'customer_webhook_id': str,
        'event_id': Optional[str],
        'event_type': str,
        'attempt_number': int,
        'status_code': Optional[int],
        'response_body': Optional[str],
        'response_headers': dict[str, str],
        'latency_ms': int,
        'error': Optional[str],
        'succeeded': bool,
        'attempted_at': str,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: queue, entered, open_now.
WeeklyQueueMovement = TypedDict(
    'WeeklyQueueMovement',
    {
        'queue': str,
        'entered': int,
        'left': Optional[int],
        'open_now': int,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: id, week_start_at, week_end_at, generated_at, queues.
WeeklyReportItem = TypedDict(
    'WeeklyReportItem',
    {
        'id': str,
        'week_start_at': str,
        'week_end_at': str,
        'generated_at': str,
        'sent_at': Optional[str],
        'sent_via': Optional[str],
        'send_error': Optional[str],
        'queues': list['WeeklyQueueMovement'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: data.
WeeklyReportListResponse = TypedDict(
    'WeeklyReportListResponse',
    {
        'data': list['WeeklyReportItem'],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: available, business_account_ids.
WhatsAppRealTestCapabilityResponse = TypedDict(
    'WhatsAppRealTestCapabilityResponse',
    {
        'available': bool,
        'business_account_ids': list[str],
        'unavailable_reason': Optional[str],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: type.
WhatsAppTemplateComponentDto = TypedDict(
    'WhatsAppTemplateComponentDto',
    {
        'type': str,
        'text': Optional[str],
        'attributes': Optional[dict[str, str]],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: simulated, real.
WhatsAppTestCapabilitiesResponse = TypedDict(
    'WhatsAppTestCapabilitiesResponse',
    {
        'simulated': 'WhatsAppTestEnvironmentCapabilityResponse',
        'real': 'WhatsAppRealTestCapabilityResponse',
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: available.
WhatsAppTestEnvironmentCapabilityResponse = TypedDict(
    'WhatsAppTestEnvironmentCapabilityResponse',
    {
        'available': bool,
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: action, text.
WritingAssistRequest = TypedDict(
    'WritingAssistRequest',
    {
        'action': str,
        'text': str,
        'tone': Optional[str],
        'language': Optional[str],
        'context': Optional[str],
        'variables': Optional[list['VariableDeclarationDto']],
    },
    total=False,
)


# Sempre presente na resposta / obrigatório no pedido: action, suggestions.
WritingAssistResponse = TypedDict(
    'WritingAssistResponse',
    {
        'action': str,
        'suggestions': list[str],
    },
    total=False,
)
