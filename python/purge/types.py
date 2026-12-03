from typing import Any, List, Union, TypedDict
from .files import InputFile as _InputFile

Update = TypedDict('Update', {
    'update_id': 'int',
    'message': 'Message',
    'edited_message': 'Message',
    'channel_post': 'Message',
    'edited_channel_post': 'Message',
    'business_connection': 'BusinessConnection',
    'business_message': 'Message',
    'edited_business_message': 'Message',
    'deleted_business_messages': 'BusinessMessagesDeleted',
    'guest_message': 'Message',
    'message_reaction': 'MessageReactionUpdated',
    'message_reaction_count': 'MessageReactionCountUpdated',
    'inline_query': 'InlineQuery',
    'chosen_inline_result': 'ChosenInlineResult',
    'callback_query': 'CallbackQuery',
    'widget_query': 'WidgetQuery',
    'shared_widget_query': 'SharedWidgetQuery',
    'shipping_query': 'ShippingQuery',
    'pre_checkout_query': 'PreCheckoutQuery',
    'purchased_paid_media': 'PaidMediaPurchased',
    'poll': 'Poll',
    'poll_answer': 'PollAnswer',
    'my_chat_member': 'ChatMemberUpdated',
    'chat_member': 'ChatMemberUpdated',
    'chat_join_request': 'ChatJoinRequest',
    'chat_boost': 'ChatBoostUpdated',
    'removed_chat_boost': 'ChatBoostRemoved',
    'managed_bot': 'ManagedBotUpdated',
    'subscription': 'BotSubscriptionUpdated',
    'stopped_message_generation': 'MessageGenerationStopped',
}, total=False)

WebhookInfo = TypedDict('WebhookInfo', {
    'url': 'str',
    'has_custom_certificate': 'bool',
    'pending_update_count': 'int',
    'ip_address': 'str',
    'last_error_date': 'int',
    'last_error_message': 'str',
    'last_synchronization_error_date': 'int',
    'max_connections': 'int',
    'allowed_updates': 'List[str]',
}, total=False)

BotFullInfo = TypedDict('BotFullInfo', {
    'id': 'int',
    'is_bot': 'bool',
    'first_name': 'str',
    'username': 'str',
    'active_usernames': 'List[str]',
    'can_join_groups': 'bool',
    'can_read_all_group_messages': 'bool',
    'supports_guest_queries': 'bool',
    'supports_inline_queries': 'bool',
    'inline_query_placeholder': 'str',
    'needs_inline_query_location': 'bool',
    'can_connect_to_business': 'bool',
    'has_main_web_app': 'bool',
    'has_topics_enabled': 'bool',
    'allows_users_to_create_topics': 'bool',
    'has_topic_sidebar': 'bool',
    'can_manage_bots': 'bool',
    'supports_join_request_queries': 'bool',
}, total=False)

User = TypedDict('User', {
    'id': 'int',
    'is_bot': 'bool',
    'first_name': 'str',
    'last_name': 'str',
    'username': 'str',
    'language_code': 'str',
    'is_premium': 'bool',
    'added_to_attachment_menu': 'bool',
}, total=False)

Chat = TypedDict('Chat', {
    'id': 'int',
    'type': 'str',
    'title': 'str',
    'username': 'str',
    'first_name': 'str',
    'last_name': 'str',
    'is_forum': 'bool',
    'is_direct_messages': 'bool',
}, total=False)

ChatFullInfo = TypedDict('ChatFullInfo', {
    'id': 'int',
    'type': 'str',
    'title': 'str',
    'username': 'str',
    'first_name': 'str',
    'last_name': 'str',
    'is_forum': 'bool',
    'is_direct_messages': 'bool',
    'accent_color_id': 'int',
    'max_reaction_count': 'int',
    'photo': 'ChatPhoto',
    'active_usernames': 'List[str]',
    'birthdate': 'Birthdate',
    'business_intro': 'BusinessIntro',
    'business_location': 'BusinessLocation',
    'business_opening_hours': 'BusinessOpeningHours',
    'personal_chat': 'Chat',
    'parent_chat': 'Chat',
    'available_reactions': 'List[ReactionType]',
    'background_custom_emoji_id': 'str',
    'profile_accent_color_id': 'int',
    'profile_background_custom_emoji_id': 'str',
    'emoji_status_custom_emoji_id': 'str',
    'emoji_status_expiration_date': 'int',
    'bio': 'str',
    'has_private_forwards': 'bool',
    'has_restricted_voice_and_video_messages': 'bool',
    'join_to_send_messages': 'bool',
    'join_by_request': 'bool',
    'description': 'str',
    'invite_link': 'str',
    'pinned_message': 'Message',
    'permissions': 'ChatPermissions',
    'accepted_gift_types': 'AcceptedGiftTypes',
    'can_send_paid_media': 'bool',
    'slow_mode_delay': 'int',
    'unrestrict_boost_count': 'int',
    'message_auto_delete_time': 'int',
    'has_aggressive_anti_spam_enabled': 'bool',
    'has_hidden_members': 'bool',
    'has_protected_content': 'bool',
    'has_visible_history': 'bool',
    'sticker_set_name': 'str',
    'can_set_sticker_set': 'bool',
    'custom_emoji_sticker_set_name': 'str',
    'linked_chat_id': 'int',
    'location': 'ChatLocation',
    'rating': 'UserRating',
    'first_profile_audio': 'Audio',
    'unique_gift_colors': 'UniqueGiftColors',
    'paid_message_star_count': 'int',
    'guard_bot': 'User',
    'community': 'Community',
    'ton_wallet_card': 'TonWalletCard',
    'share_theme': 'ChatShareTheme',
}, total=False)

Message = TypedDict('Message', {
    'message_id': 'int',
    'message_thread_id': 'int',
    'direct_messages_topic': 'DirectMessagesTopic',
    'from': 'User',
    'sender_chat': 'Chat',
    'sender_boost_count': 'int',
    'sender_business_bot': 'User',
    'sender_tag': 'str',
    'receiver_user': 'User',
    'ephemeral_message_id': 'int',
    'date': 'int',
    'guest_query_id': 'str',
    'business_connection_id': 'str',
    'chat': 'Chat',
    'forward_origin': 'MessageOrigin',
    'is_topic_message': 'bool',
    'is_automatic_forward': 'bool',
    'reply_to_message': 'Message',
    'external_reply': 'ExternalReplyInfo',
    'quote': 'TextQuote',
    'reply_to_story': 'Story',
    'reply_to_checklist_task_id': 'int',
    'reply_to_poll_option_id': 'str',
    'via_bot': 'User',
    'guest_bot_caller_user': 'User',
    'guest_bot_caller_chat': 'Chat',
    'edit_date': 'int',
    'has_protected_content': 'bool',
    'is_from_offline': 'bool',
    'is_paid_post': 'bool',
    'media_group_id': 'str',
    'author_signature': 'str',
    'paid_star_count': 'int',
    'text': 'str',
    'entities': 'List[MessageEntity]',
    'link_preview_options': 'LinkPreviewOptions',
    'suggested_post_info': 'SuggestedPostInfo',
    'effect_id': 'str',
    'rich_message': 'RichMessage',
    'animation': 'Animation',
    'audio': 'Audio',
    'document': 'Document',
    'live_photo': 'LivePhoto',
    'paid_media': 'PaidMediaInfo',
    'photo': 'List[PhotoSize]',
    'sticker': 'Sticker',
    'story': 'Story',
    'video': 'Video',
    'video_note': 'VideoNote',
    'voice': 'Voice',
    'widget': 'Widget',
    'caption': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'has_media_spoiler': 'bool',
    'checklist': 'Checklist',
    'contact': 'Contact',
    'dice': 'Dice',
    'game': 'Game',
    'poll': 'Poll',
    'venue': 'Venue',
    'location': 'Location',
    'new_chat_members': 'List[User]',
    'left_chat_member': 'User',
    'chat_owner_left': 'ChatOwnerLeft',
    'chat_owner_changed': 'ChatOwnerChanged',
    'new_chat_title': 'str',
    'new_chat_photo': 'List[PhotoSize]',
    'delete_chat_photo': 'bool',
    'group_chat_created': 'bool',
    'supergroup_chat_created': 'bool',
    'channel_chat_created': 'bool',
    'message_auto_delete_timer_changed': 'MessageAutoDeleteTimerChanged',
    'migrate_to_chat_id': 'int',
    'migrate_from_chat_id': 'int',
    'pinned_message': 'MaybeInaccessibleMessage',
    'invoice': 'Invoice',
    'successful_payment': 'SuccessfulPayment',
    'refunded_payment': 'RefundedPayment',
    'users_shared': 'UsersShared',
    'chat_shared': 'ChatShared',
    'gift': 'GiftInfo',
    'unique_gift': 'UniqueGiftInfo',
    'gift_upgrade_sent': 'GiftInfo',
    'connected_website': 'str',
    'write_access_allowed': 'WriteAccessAllowed',
    'passport_data': 'PassportData',
    'proximity_alert_triggered': 'ProximityAlertTriggered',
    'boost_added': 'ChatBoostAdded',
    'chat_background_set': 'ChatBackground',
    'checklist_tasks_done': 'ChecklistTasksDone',
    'checklist_tasks_added': 'ChecklistTasksAdded',
    'community_chat_added': 'CommunityChatAdded',
    'community_chat_joined': 'CommunityChatJoined',
    'community_chat_removed': 'CommunityChatRemoved',
    'direct_message_price_changed': 'DirectMessagePriceChanged',
    'forum_topic_created': 'ForumTopicCreated',
    'forum_topic_edited': 'ForumTopicEdited',
    'forum_topic_closed': 'ForumTopicClosed',
    'forum_topic_reopened': 'ForumTopicReopened',
    'general_forum_topic_hidden': 'GeneralForumTopicHidden',
    'general_forum_topic_unhidden': 'GeneralForumTopicUnhidden',
    'giveaway_created': 'GiveawayCreated',
    'giveaway': 'Giveaway',
    'giveaway_winners': 'GiveawayWinners',
    'giveaway_completed': 'GiveawayCompleted',
    'managed_bot_created': 'ManagedBotCreated',
    'paid_message_price_changed': 'PaidMessagePriceChanged',
    'paid_messages_waived': 'PaidMessagesWaived',
    'poll_option_added': 'PollOptionAdded',
    'poll_option_deleted': 'PollOptionDeleted',
    'suggested_post_approved': 'SuggestedPostApproved',
    'suggested_post_approval_failed': 'SuggestedPostApprovalFailed',
    'suggested_post_declined': 'SuggestedPostDeclined',
    'suggested_post_paid': 'SuggestedPostPaid',
    'suggested_post_refunded': 'SuggestedPostRefunded',
    'ton_wallet_transfer': 'TonWalletTransfer',
    'video_chat_scheduled': 'VideoChatScheduled',
    'video_chat_started': 'VideoChatStarted',
    'video_chat_ended': 'VideoChatEnded',
    'video_chat_participants_invited': 'VideoChatParticipantsInvited',
    'web_app_data': 'WebAppData',
    'reply_markup': 'InlineKeyboardMarkup',
}, total=False)

MessageId = TypedDict('MessageId', {
    'message_id': 'int',
}, total=False)

InaccessibleMessage = TypedDict('InaccessibleMessage', {
    'chat': 'Chat',
    'message_id': 'int',
    'date': 'int',
}, total=False)

MaybeInaccessibleMessage = TypedDict('MaybeInaccessibleMessage', {
}, total=False)

MessageEntity = TypedDict('MessageEntity', {
    'type': 'str',
    'offset': 'int',
    'length': 'int',
    'url': 'str',
    'user': 'User',
    'language': 'str',
    'custom_emoji_id': 'str',
    'unix_time': 'int',
    'date_time_format': 'str',
}, total=False)

TextQuote = TypedDict('TextQuote', {
    'text': 'str',
    'entities': 'List[MessageEntity]',
    'rich_texts': 'List[RichText]',
    'position': 'int',
    'is_manual': 'bool',
}, total=False)

ExternalReplyInfo = TypedDict('ExternalReplyInfo', {
    'origin': 'MessageOrigin',
    'chat': 'Chat',
    'message_id': 'int',
    'link_preview_options': 'LinkPreviewOptions',
    'animation': 'Animation',
    'audio': 'Audio',
    'document': 'Document',
    'live_photo': 'LivePhoto',
    'paid_media': 'PaidMediaInfo',
    'photo': 'List[PhotoSize]',
    'sticker': 'Sticker',
    'story': 'Story',
    'video': 'Video',
    'video_note': 'VideoNote',
    'voice': 'Voice',
    'widget': 'Widget',
    'has_media_spoiler': 'bool',
    'checklist': 'Checklist',
    'contact': 'Contact',
    'dice': 'Dice',
    'game': 'Game',
    'giveaway': 'Giveaway',
    'giveaway_winners': 'GiveawayWinners',
    'invoice': 'Invoice',
    'location': 'Location',
    'poll': 'Poll',
    'venue': 'Venue',
}, total=False)

ReplyParameters = TypedDict('ReplyParameters', {
    'message_id': 'int',
    'chat_id': 'Union[int, str]',
    'ephemeral_message_id': 'int',
    'allow_sending_without_reply': 'bool',
    'quote': 'str',
    'quote_parse_mode': 'str',
    'quote_entities': 'List[MessageEntity]',
    'quote_rich_texts': 'List[RichText]',
    'quote_position': 'int',
    'checklist_task_id': 'int',
    'poll_option_id': 'str',
}, total=False)

EphemeralMessageParameters = TypedDict('EphemeralMessageParameters', {
    'receiver_user_id': 'int',
    'callback_query_id': 'str',
    'replace_callback_query_message': 'bool',
}, total=False)

MessageOrigin = TypedDict('MessageOrigin', {
}, total=False)

MessageOriginUser = TypedDict('MessageOriginUser', {
    'type': 'str',
    'date': 'int',
    'sender_user': 'User',
}, total=False)

MessageOriginHiddenUser = TypedDict('MessageOriginHiddenUser', {
    'type': 'str',
    'date': 'int',
    'sender_user_name': 'str',
}, total=False)

MessageOriginChat = TypedDict('MessageOriginChat', {
    'type': 'str',
    'date': 'int',
    'sender_chat': 'Chat',
    'author_signature': 'str',
}, total=False)

MessageOriginChannel = TypedDict('MessageOriginChannel', {
    'type': 'str',
    'date': 'int',
    'chat': 'Chat',
    'message_id': 'int',
    'author_signature': 'str',
}, total=False)

PhotoSize = TypedDict('PhotoSize', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'width': 'int',
    'height': 'int',
    'file_size': 'int',
}, total=False)

Animation = TypedDict('Animation', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
    'thumbnail': 'PhotoSize',
    'file_name': 'str',
    'mime_type': 'str',
    'file_size': 'int',
}, total=False)

Audio = TypedDict('Audio', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'duration': 'int',
    'performer': 'str',
    'title': 'str',
    'file_name': 'str',
    'mime_type': 'str',
    'file_size': 'int',
    'thumbnail': 'PhotoSize',
}, total=False)

Document = TypedDict('Document', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'thumbnail': 'PhotoSize',
    'file_name': 'str',
    'mime_type': 'str',
    'file_size': 'int',
}, total=False)

LivePhoto = TypedDict('LivePhoto', {
    'photo': 'List[PhotoSize]',
    'file_id': 'str',
    'file_unique_id': 'str',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
    'mime_type': 'str',
    'file_size': 'int',
}, total=False)

Story = TypedDict('Story', {
    'chat': 'Chat',
    'id': 'int',
}, total=False)

VideoQuality = TypedDict('VideoQuality', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'width': 'int',
    'height': 'int',
    'codec': 'str',
    'file_size': 'int',
}, total=False)

Video = TypedDict('Video', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
    'thumbnail': 'PhotoSize',
    'cover': 'List[PhotoSize]',
    'start_timestamp': 'int',
    'qualities': 'List[VideoQuality]',
    'file_name': 'str',
    'mime_type': 'str',
    'file_size': 'int',
}, total=False)

VideoNote = TypedDict('VideoNote', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'length': 'int',
    'duration': 'int',
    'thumbnail': 'PhotoSize',
    'file_size': 'int',
}, total=False)

Voice = TypedDict('Voice', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'duration': 'int',
    'mime_type': 'str',
    'file_size': 'int',
}, total=False)

Widget = TypedDict('Widget', {
    'id': 'str',
    'width': 'int',
    'height': 'int',
    'html': 'str',
    'public_data': 'str',
    'chat_data': 'str',
}, total=False)

PaidMediaInfo = TypedDict('PaidMediaInfo', {
    'star_count': 'int',
    'paid_media': 'List[PaidMedia]',
}, total=False)

PaidMedia = TypedDict('PaidMedia', {
}, total=False)

PaidMediaLivePhoto = TypedDict('PaidMediaLivePhoto', {
    'type': 'str',
    'live_photo': 'LivePhoto',
}, total=False)

PaidMediaPhoto = TypedDict('PaidMediaPhoto', {
    'type': 'str',
    'photo': 'List[PhotoSize]',
}, total=False)

PaidMediaPreview = TypedDict('PaidMediaPreview', {
    'type': 'str',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
}, total=False)

PaidMediaVideo = TypedDict('PaidMediaVideo', {
    'type': 'str',
    'video': 'Video',
}, total=False)

Contact = TypedDict('Contact', {
    'phone_number': 'str',
    'first_name': 'str',
    'last_name': 'str',
    'user_id': 'int',
    'vcard': 'str',
}, total=False)

Dice = TypedDict('Dice', {
    'emoji': 'str',
    'value': 'int',
}, total=False)

Link = TypedDict('Link', {
    'url': 'str',
}, total=False)

PollMedia = TypedDict('PollMedia', {
    'animation': 'Animation',
    'audio': 'Audio',
    'document': 'Document',
    'link': 'Link',
    'live_photo': 'LivePhoto',
    'location': 'Location',
    'photo': 'List[PhotoSize]',
    'sticker': 'Sticker',
    'venue': 'Venue',
    'video': 'Video',
}, total=False)

InputPollMedia = TypedDict('InputPollMedia', {
}, total=False)

InputPollOptionMedia = TypedDict('InputPollOptionMedia', {
}, total=False)

PollOption = TypedDict('PollOption', {
    'persistent_id': 'str',
    'text': 'str',
    'text_entities': 'List[MessageEntity]',
    'media': 'PollMedia',
    'voter_count': 'int',
    'added_by_user': 'User',
    'added_by_chat': 'Chat',
    'addition_date': 'int',
}, total=False)

InputPollOption = TypedDict('InputPollOption', {
    'text': 'str',
    'text_parse_mode': 'str',
    'text_entities': 'List[MessageEntity]',
    'media': 'InputPollOptionMedia',
}, total=False)

PollAnswer = TypedDict('PollAnswer', {
    'poll_id': 'str',
    'voter_chat': 'Chat',
    'user': 'User',
    'option_ids': 'List[int]',
    'option_persistent_ids': 'List[str]',
}, total=False)

Poll = TypedDict('Poll', {
    'id': 'str',
    'question': 'str',
    'question_entities': 'List[MessageEntity]',
    'options': 'List[PollOption]',
    'total_voter_count': 'int',
    'is_closed': 'bool',
    'is_anonymous': 'bool',
    'type': 'str',
    'allows_multiple_answers': 'bool',
    'allows_revoting': 'bool',
    'members_only': 'bool',
    'country_codes': 'List[str]',
    'correct_option_ids': 'List[int]',
    'explanation': 'str',
    'explanation_entities': 'List[MessageEntity]',
    'explanation_media': 'PollMedia',
    'open_period': 'int',
    'close_date': 'int',
    'description': 'str',
    'description_entities': 'List[MessageEntity]',
    'media': 'PollMedia',
}, total=False)

ChecklistTask = TypedDict('ChecklistTask', {
    'id': 'int',
    'text': 'str',
    'text_entities': 'List[MessageEntity]',
    'completed_by_user': 'User',
    'completed_by_chat': 'Chat',
    'completion_date': 'int',
}, total=False)

Checklist = TypedDict('Checklist', {
    'title': 'str',
    'title_entities': 'List[MessageEntity]',
    'tasks': 'List[ChecklistTask]',
    'others_can_add_tasks': 'bool',
    'others_can_mark_tasks_as_done': 'bool',
}, total=False)

InputChecklistTask = TypedDict('InputChecklistTask', {
    'id': 'int',
    'text': 'str',
    'parse_mode': 'str',
    'text_entities': 'List[MessageEntity]',
}, total=False)

InputChecklist = TypedDict('InputChecklist', {
    'title': 'str',
    'parse_mode': 'str',
    'title_entities': 'List[MessageEntity]',
    'tasks': 'List[InputChecklistTask]',
    'others_can_add_tasks': 'bool',
    'others_can_mark_tasks_as_done': 'bool',
}, total=False)

Location = TypedDict('Location', {
    'latitude': 'float',
    'longitude': 'float',
    'horizontal_accuracy': 'float',
    'live_period': 'int',
    'heading': 'int',
    'proximity_alert_radius': 'int',
}, total=False)

Venue = TypedDict('Venue', {
    'location': 'Location',
    'title': 'str',
    'address': 'str',
    'foursquare_id': 'str',
    'foursquare_type': 'str',
    'google_place_id': 'str',
    'google_place_type': 'str',
}, total=False)

WebAppData = TypedDict('WebAppData', {
    'data': 'str',
    'button_text': 'str',
}, total=False)

ProximityAlertTriggered = TypedDict('ProximityAlertTriggered', {
    'traveler': 'User',
    'watcher': 'User',
    'distance': 'int',
}, total=False)

MessageAutoDeleteTimerChanged = TypedDict('MessageAutoDeleteTimerChanged', {
    'message_auto_delete_time': 'int',
}, total=False)

ManagedBotCreated = TypedDict('ManagedBotCreated', {
    'bot': 'User',
}, total=False)

ManagedBotUpdated = TypedDict('ManagedBotUpdated', {
    'user': 'User',
    'bot': 'User',
}, total=False)

BotSubscriptionUpdated = TypedDict('BotSubscriptionUpdated', {
    'user': 'User',
    'invoice_payload': 'str',
    'state': 'str',
}, total=False)

MessageGenerationStopped = TypedDict('MessageGenerationStopped', {
    'chat': 'Chat',
    'message_thread_id': 'int',
    'draft_id': 'int',
}, total=False)

PollOptionAdded = TypedDict('PollOptionAdded', {
    'poll_message': 'MaybeInaccessibleMessage',
    'option_persistent_id': 'str',
    'option_text': 'str',
    'option_text_entities': 'List[MessageEntity]',
}, total=False)

PollOptionDeleted = TypedDict('PollOptionDeleted', {
    'poll_message': 'MaybeInaccessibleMessage',
    'option_persistent_id': 'str',
    'option_text': 'str',
    'option_text_entities': 'List[MessageEntity]',
}, total=False)

ChatBoostAdded = TypedDict('ChatBoostAdded', {
    'boost_count': 'int',
}, total=False)

BackgroundFill = TypedDict('BackgroundFill', {
}, total=False)

BackgroundFillSolid = TypedDict('BackgroundFillSolid', {
    'type': 'str',
    'color': 'int',
}, total=False)

BackgroundFillGradient = TypedDict('BackgroundFillGradient', {
    'type': 'str',
    'top_color': 'int',
    'bottom_color': 'int',
    'rotation_angle': 'int',
}, total=False)

BackgroundFillFreeformGradient = TypedDict('BackgroundFillFreeformGradient', {
    'type': 'str',
    'colors': 'List[int]',
}, total=False)

BackgroundType = TypedDict('BackgroundType', {
}, total=False)

BackgroundTypeFill = TypedDict('BackgroundTypeFill', {
    'type': 'str',
    'fill': 'BackgroundFill',
    'dark_theme_dimming': 'int',
}, total=False)

BackgroundTypeWallpaper = TypedDict('BackgroundTypeWallpaper', {
    'type': 'str',
    'document': 'Document',
    'dark_theme_dimming': 'int',
    'is_blurred': 'bool',
    'is_moving': 'bool',
}, total=False)

BackgroundTypePattern = TypedDict('BackgroundTypePattern', {
    'type': 'str',
    'document': 'Document',
    'fill': 'BackgroundFill',
    'intensity': 'int',
    'is_inverted': 'bool',
    'is_moving': 'bool',
}, total=False)

BackgroundTypeChatTheme = TypedDict('BackgroundTypeChatTheme', {
    'type': 'str',
    'theme_name': 'str',
}, total=False)

ChatBackground = TypedDict('ChatBackground', {
    'type': 'BackgroundType',
}, total=False)

ChecklistTasksDone = TypedDict('ChecklistTasksDone', {
    'checklist_message': 'Message',
    'marked_as_done_task_ids': 'List[int]',
    'marked_as_not_done_task_ids': 'List[int]',
}, total=False)

ChecklistTasksAdded = TypedDict('ChecklistTasksAdded', {
    'checklist_message': 'Message',
    'tasks': 'List[ChecklistTask]',
}, total=False)

CommunityChatAdded = TypedDict('CommunityChatAdded', {
    'community': 'Community',
}, total=False)

CommunityChatJoined = TypedDict('CommunityChatJoined', {
    'community': 'Community',
}, total=False)

CommunityChatRemoved = TypedDict('CommunityChatRemoved', {
}, total=False)

ForumTopicCreated = TypedDict('ForumTopicCreated', {
    'name': 'str',
    'icon_color': 'int',
    'icon_custom_emoji_id': 'str',
    'is_name_implicit': 'bool',
}, total=False)

ForumTopicClosed = TypedDict('ForumTopicClosed', {
}, total=False)

ForumTopicEdited = TypedDict('ForumTopicEdited', {
    'name': 'str',
    'icon_custom_emoji_id': 'str',
}, total=False)

ForumTopicReopened = TypedDict('ForumTopicReopened', {
}, total=False)

GeneralForumTopicHidden = TypedDict('GeneralForumTopicHidden', {
}, total=False)

GeneralForumTopicUnhidden = TypedDict('GeneralForumTopicUnhidden', {
}, total=False)

SharedUser = TypedDict('SharedUser', {
    'user_id': 'int',
    'first_name': 'str',
    'last_name': 'str',
    'username': 'str',
    'photo': 'List[PhotoSize]',
}, total=False)

UsersShared = TypedDict('UsersShared', {
    'request_id': 'int',
    'users': 'List[SharedUser]',
}, total=False)

ChatShared = TypedDict('ChatShared', {
    'request_id': 'int',
    'chat_id': 'int',
    'title': 'str',
    'username': 'str',
    'photo': 'List[PhotoSize]',
}, total=False)

WriteAccessAllowed = TypedDict('WriteAccessAllowed', {
    'from_request': 'bool',
    'web_app_name': 'str',
    'from_attachment_menu': 'bool',
    'inviter': 'User',
}, total=False)

VideoChatScheduled = TypedDict('VideoChatScheduled', {
    'start_date': 'int',
}, total=False)

VideoChatStarted = TypedDict('VideoChatStarted', {
}, total=False)

VideoChatEnded = TypedDict('VideoChatEnded', {
    'duration': 'int',
}, total=False)

VideoChatParticipantsInvited = TypedDict('VideoChatParticipantsInvited', {
    'users': 'List[User]',
}, total=False)

PaidMessagePriceChanged = TypedDict('PaidMessagePriceChanged', {
    'paid_message_star_count': 'int',
}, total=False)

DirectMessagePriceChanged = TypedDict('DirectMessagePriceChanged', {
    'are_direct_messages_enabled': 'bool',
    'direct_message_star_count': 'int',
}, total=False)

SuggestedPostApproved = TypedDict('SuggestedPostApproved', {
    'suggested_post_message': 'Message',
    'price': 'SuggestedPostPrice',
    'send_date': 'int',
}, total=False)

SuggestedPostApprovalFailed = TypedDict('SuggestedPostApprovalFailed', {
    'suggested_post_message': 'Message',
    'price': 'SuggestedPostPrice',
}, total=False)

SuggestedPostDeclined = TypedDict('SuggestedPostDeclined', {
    'suggested_post_message': 'Message',
    'comment': 'str',
}, total=False)

SuggestedPostPaid = TypedDict('SuggestedPostPaid', {
    'suggested_post_message': 'Message',
    'currency': 'str',
    'amount': 'int',
    'star_amount': 'StarAmount',
}, total=False)

SuggestedPostRefunded = TypedDict('SuggestedPostRefunded', {
    'suggested_post_message': 'Message',
    'reason': 'str',
}, total=False)

PaidMessagesWaived = TypedDict('PaidMessagesWaived', {
}, total=False)

TonWalletTransfer = TypedDict('TonWalletTransfer', {
    'transaction_id': 'str',
    'peer_address': 'str',
    'amount': 'str',
    'comment': 'str',
}, total=False)

GiveawayCreated = TypedDict('GiveawayCreated', {
    'prize_star_count': 'int',
}, total=False)

Giveaway = TypedDict('Giveaway', {
    'chats': 'List[Chat]',
    'winners_selection_date': 'int',
    'winner_count': 'int',
    'only_new_members': 'bool',
    'has_public_winners': 'bool',
    'prize_description': 'str',
    'country_codes': 'List[str]',
    'prize_star_count': 'int',
    'premium_subscription_month_count': 'int',
}, total=False)

GiveawayWinners = TypedDict('GiveawayWinners', {
    'chat': 'Chat',
    'giveaway_message_id': 'int',
    'winners_selection_date': 'int',
    'winner_count': 'int',
    'winners': 'List[User]',
    'additional_chat_count': 'int',
    'prize_star_count': 'int',
    'premium_subscription_month_count': 'int',
    'unclaimed_prize_count': 'int',
    'only_new_members': 'bool',
    'was_refunded': 'bool',
    'prize_description': 'str',
}, total=False)

GiveawayCompleted = TypedDict('GiveawayCompleted', {
    'winner_count': 'int',
    'unclaimed_prize_count': 'int',
    'giveaway_message': 'Message',
    'is_star_giveaway': 'bool',
}, total=False)

LinkPreviewOptions = TypedDict('LinkPreviewOptions', {
    'is_disabled': 'bool',
    'url': 'str',
    'prefer_small_media': 'bool',
    'prefer_large_media': 'bool',
    'show_above_text': 'bool',
}, total=False)

SuggestedPostPrice = TypedDict('SuggestedPostPrice', {
    'currency': 'str',
    'amount': 'int',
}, total=False)

SuggestedPostInfo = TypedDict('SuggestedPostInfo', {
    'state': 'str',
    'price': 'SuggestedPostPrice',
    'send_date': 'int',
}, total=False)

SuggestedPostParameters = TypedDict('SuggestedPostParameters', {
    'price': 'SuggestedPostPrice',
    'send_date': 'int',
}, total=False)

DirectMessagesTopic = TypedDict('DirectMessagesTopic', {
    'topic_id': 'int',
    'user': 'User',
}, total=False)

UserProfilePhotos = TypedDict('UserProfilePhotos', {
    'total_count': 'int',
    'photos': 'List[List[PhotoSize]]',
}, total=False)

UserProfileAudios = TypedDict('UserProfileAudios', {
    'total_count': 'int',
    'audios': 'List[Audio]',
}, total=False)

File = TypedDict('File', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'file_size': 'int',
    'file_path': 'str',
}, total=False)

WebAppInfo = TypedDict('WebAppInfo', {
    'url': 'str',
}, total=False)

ReplyKeyboardMarkup = TypedDict('ReplyKeyboardMarkup', {
    'keyboard': 'List[List[KeyboardButton]]',
    'is_persistent': 'bool',
    'resize_keyboard': 'bool',
    'one_time_keyboard': 'bool',
    'input_field_placeholder': 'str',
    'selective': 'bool',
    'force_reply': 'bool',
}, total=False)

KeyboardButton = TypedDict('KeyboardButton', {
    'text': 'str',
    'icon_custom_emoji_id': 'str',
    'style': 'str',
    'request_users': 'KeyboardButtonRequestUsers',
    'request_chat': 'KeyboardButtonRequestChat',
    'request_managed_bot': 'KeyboardButtonRequestManagedBot',
    'request_contact': 'bool',
    'request_location': 'bool',
    'request_poll': 'KeyboardButtonPollType',
    'web_app': 'WebAppInfo',
}, total=False)

KeyboardButtonRequestUsers = TypedDict('KeyboardButtonRequestUsers', {
    'request_id': 'int',
    'user_is_bot': 'bool',
    'user_is_premium': 'bool',
    'max_quantity': 'int',
    'request_name': 'bool',
    'request_username': 'bool',
    'request_photo': 'bool',
}, total=False)

KeyboardButtonRequestChat = TypedDict('KeyboardButtonRequestChat', {
    'request_id': 'int',
    'chat_is_channel': 'bool',
    'chat_is_forum': 'bool',
    'chat_has_username': 'bool',
    'chat_is_created': 'bool',
    'user_administrator_rights': 'ChatAdministratorRights',
    'bot_administrator_rights': 'ChatAdministratorRights',
    'bot_is_member': 'bool',
    'request_title': 'bool',
    'request_username': 'bool',
    'request_photo': 'bool',
}, total=False)

KeyboardButtonRequestManagedBot = TypedDict('KeyboardButtonRequestManagedBot', {
    'request_id': 'int',
    'suggested_name': 'str',
    'suggested_username': 'str',
}, total=False)

KeyboardButtonPollType = TypedDict('KeyboardButtonPollType', {
    'type': 'str',
}, total=False)

ReplyKeyboardRemove = TypedDict('ReplyKeyboardRemove', {
    'remove_keyboard': 'bool',
    'selective': 'bool',
}, total=False)

InlineKeyboardMarkup = TypedDict('InlineKeyboardMarkup', {
    'inline_keyboard': 'List[List[InlineKeyboardButton]]',
    'force_reply': 'bool',
}, total=False)

InlineKeyboardButton = TypedDict('InlineKeyboardButton', {
    'text': 'str',
    'icon_custom_emoji_id': 'str',
    'style': 'str',
    'url': 'str',
    'callback_data': 'str',
    'web_app': 'WebAppInfo',
    'login_url': 'LoginUrl',
    'switch_inline_query': 'str',
    'switch_inline_query_current_chat': 'str',
    'switch_inline_query_chosen_chat': 'SwitchInlineQueryChosenChat',
    'copy_text': 'CopyTextButton',
    'callback_game': 'CallbackGame',
    'pay': 'bool',
    'disabled': 'DisabledButton',
}, total=False)

LoginUrl = TypedDict('LoginUrl', {
    'url': 'str',
    'forward_text': 'str',
    'bot_username': 'str',
    'request_write_access': 'bool',
}, total=False)

SwitchInlineQueryChosenChat = TypedDict('SwitchInlineQueryChosenChat', {
    'query': 'str',
    'allow_user_chats': 'bool',
    'allow_bot_chats': 'bool',
    'allow_group_chats': 'bool',
    'allow_channel_chats': 'bool',
}, total=False)

CopyTextButton = TypedDict('CopyTextButton', {
    'text': 'str',
}, total=False)

DisabledButton = TypedDict('DisabledButton', {
}, total=False)

CallbackQuery = TypedDict('CallbackQuery', {
    'id': 'str',
    'from': 'User',
    'message': 'MaybeInaccessibleMessage',
    'inline_message_id': 'str',
    'chat_instance': 'str',
    'data': 'str',
    'game_short_name': 'str',
}, total=False)

WidgetQueryType = TypedDict('WidgetQueryType', {
}, total=False)

WidgetQueryTypeData = TypedDict('WidgetQueryTypeData', {
    'type': 'str',
    'wallet_card': 'TonWalletCard',
}, total=False)

WidgetQueryTypeSignData = TypedDict('WidgetQueryTypeSignData', {
    'type': 'str',
    'wallet': 'WidgetQueryWallet',
    'sign_data': 'str',
}, total=False)

WidgetQueryTypeSentTransaction = TypedDict('WidgetQueryTypeSentTransaction', {
    'type': 'str',
    'wallet': 'WidgetQueryWallet',
    'msg_hash': 'str',
}, total=False)

WidgetQueryWallet = TypedDict('WidgetQueryWallet', {
    'address': 'str',
    'amount': 'str',
    'public_key': 'str',
    'state_init': 'str',
}, total=False)

WidgetQuery = TypedDict('WidgetQuery', {
    'id': 'str',
    'from': 'User',
    'chat': 'Chat',
    'message_id': 'int',
    'inline_message_id': 'str',
    'chat_instance': 'str',
    'chat_type': 'str',
    'type': 'WidgetQueryType',
    'data': 'str',
    'widget_id': 'str',
}, total=False)

SharedWidgetQuery = TypedDict('SharedWidgetQuery', {
    'id': 'str',
    'from': 'User',
    'type': 'WidgetQueryType',
    'data': 'str',
    'widget_id': 'str',
}, total=False)

ForceReply = TypedDict('ForceReply', {
    'force_reply': 'bool',
    'input_field_placeholder': 'str',
    'selective': 'bool',
}, total=False)

Community = TypedDict('Community', {
    'id': 'int',
    'name': 'str',
}, total=False)

ChatPhoto = TypedDict('ChatPhoto', {
    'small_file_id': 'str',
    'small_file_unique_id': 'str',
    'big_file_id': 'str',
    'big_file_unique_id': 'str',
}, total=False)

ChatInviteLink = TypedDict('ChatInviteLink', {
    'invite_link': 'str',
    'creator': 'User',
    'creates_join_request': 'bool',
    'is_primary': 'bool',
    'is_revoked': 'bool',
    'name': 'str',
    'expire_date': 'int',
    'member_limit': 'int',
    'pending_join_request_count': 'int',
    'subscription_period': 'int',
    'subscription_price': 'int',
}, total=False)

ChatAdministratorRights = TypedDict('ChatAdministratorRights', {
    'is_anonymous': 'bool',
    'can_manage_chat': 'bool',
    'can_delete_messages': 'bool',
    'can_manage_video_chats': 'bool',
    'can_restrict_members': 'bool',
    'can_promote_members': 'bool',
    'can_change_info': 'bool',
    'can_invite_users': 'bool',
    'can_post_stories': 'bool',
    'can_edit_stories': 'bool',
    'can_delete_stories': 'bool',
    'can_post_messages': 'bool',
    'can_edit_messages': 'bool',
    'can_pin_messages': 'bool',
    'can_manage_topics': 'bool',
    'can_manage_direct_messages': 'bool',
    'can_manage_tags': 'bool',
    'can_send_welcome_messages': 'bool',
}, total=False)

ChatMemberUpdated = TypedDict('ChatMemberUpdated', {
    'chat': 'Chat',
    'from': 'User',
    'date': 'int',
    'old_chat_member': 'ChatMember',
    'new_chat_member': 'ChatMember',
    'invite_link': 'ChatInviteLink',
    'via_join_request': 'bool',
    'via_chat_folder_invite_link': 'bool',
}, total=False)

ChatMember = TypedDict('ChatMember', {
}, total=False)

ChatMemberOwner = TypedDict('ChatMemberOwner', {
    'status': 'str',
    'user': 'User',
    'is_anonymous': 'bool',
    'custom_title': 'str',
}, total=False)

ChatMemberAdministrator = TypedDict('ChatMemberAdministrator', {
    'status': 'str',
    'user': 'User',
    'can_be_edited': 'bool',
    'is_anonymous': 'bool',
    'can_manage_chat': 'bool',
    'can_delete_messages': 'bool',
    'can_manage_video_chats': 'bool',
    'can_restrict_members': 'bool',
    'can_promote_members': 'bool',
    'can_change_info': 'bool',
    'can_invite_users': 'bool',
    'can_post_stories': 'bool',
    'can_edit_stories': 'bool',
    'can_delete_stories': 'bool',
    'can_post_messages': 'bool',
    'can_edit_messages': 'bool',
    'can_pin_messages': 'bool',
    'can_manage_topics': 'bool',
    'can_manage_direct_messages': 'bool',
    'can_manage_tags': 'bool',
    'can_send_welcome_messages': 'bool',
    'custom_title': 'str',
}, total=False)

ChatMemberMember = TypedDict('ChatMemberMember', {
    'status': 'str',
    'tag': 'str',
    'user': 'User',
    'until_date': 'int',
}, total=False)

ChatMemberRestricted = TypedDict('ChatMemberRestricted', {
    'status': 'str',
    'tag': 'str',
    'user': 'User',
    'is_member': 'bool',
    'can_send_messages': 'bool',
    'can_send_audios': 'bool',
    'can_send_documents': 'bool',
    'can_send_photos': 'bool',
    'can_send_videos': 'bool',
    'can_send_video_notes': 'bool',
    'can_send_voice_notes': 'bool',
    'can_send_polls': 'bool',
    'can_send_other_messages': 'bool',
    'can_add_web_page_previews': 'bool',
    'can_react_to_messages': 'bool',
    'can_edit_tag': 'bool',
    'can_change_info': 'bool',
    'can_invite_users': 'bool',
    'can_pin_messages': 'bool',
    'can_manage_topics': 'bool',
    'until_date': 'int',
}, total=False)

ChatMemberLeft = TypedDict('ChatMemberLeft', {
    'status': 'str',
    'user': 'User',
}, total=False)

ChatMemberBanned = TypedDict('ChatMemberBanned', {
    'status': 'str',
    'user': 'User',
    'until_date': 'int',
}, total=False)

ChatJoinRequest = TypedDict('ChatJoinRequest', {
    'chat': 'Chat',
    'from': 'User',
    'user_chat_id': 'int',
    'date': 'int',
    'bio': 'str',
    'invite_link': 'ChatInviteLink',
    'query_id': 'str',
}, total=False)

ChatPermissions = TypedDict('ChatPermissions', {
    'can_send_messages': 'bool',
    'can_send_audios': 'bool',
    'can_send_documents': 'bool',
    'can_send_photos': 'bool',
    'can_send_videos': 'bool',
    'can_send_video_notes': 'bool',
    'can_send_voice_notes': 'bool',
    'can_send_polls': 'bool',
    'can_send_other_messages': 'bool',
    'can_add_web_page_previews': 'bool',
    'can_react_to_messages': 'bool',
    'can_edit_tag': 'bool',
    'can_change_info': 'bool',
    'can_invite_users': 'bool',
    'can_pin_messages': 'bool',
    'can_manage_topics': 'bool',
}, total=False)

Birthdate = TypedDict('Birthdate', {
    'day': 'int',
    'month': 'int',
    'year': 'int',
}, total=False)

BusinessIntro = TypedDict('BusinessIntro', {
    'title': 'str',
    'message': 'str',
    'sticker': 'Sticker',
}, total=False)

BusinessLocation = TypedDict('BusinessLocation', {
    'address': 'str',
    'location': 'Location',
}, total=False)

BusinessOpeningHoursInterval = TypedDict('BusinessOpeningHoursInterval', {
    'opening_minute': 'int',
    'closing_minute': 'int',
}, total=False)

BusinessOpeningHours = TypedDict('BusinessOpeningHours', {
    'time_zone_name': 'str',
    'opening_hours': 'List[BusinessOpeningHoursInterval]',
}, total=False)

UserRating = TypedDict('UserRating', {
    'level': 'int',
    'rating': 'int',
    'current_level_rating': 'int',
    'next_level_rating': 'int',
}, total=False)

AreaPosition = TypedDict('AreaPosition', {
    'x_percentage': 'float',
    'y_percentage': 'float',
    'width_percentage': 'float',
    'height_percentage': 'float',
    'rotation_angle': 'float',
    'corner_radius_percentage': 'float',
}, total=False)

TonNft = TypedDict('TonNft', {
    'address': 'str',
    'collection_address': 'str',
    'index': 'str',
    'name': 'str',
    'description': 'str',
    'attributes': 'List[TonNftAttribute]',
    'gift': 'UniqueGift',
}, total=False)

TonNftAttribute = TypedDict('TonNftAttribute', {
    'trait_type': 'str',
    'value': 'str',
}, total=False)

TonWalletCardSticker = TypedDict('TonWalletCardSticker', {
    'position': 'AreaPosition',
    'nft': 'TonNft',
}, total=False)

TonWalletCard = TypedDict('TonWalletCard', {
    'address': 'str',
    'amount': 'str',
    'stickers': 'List[TonWalletCardSticker]',
    'background_nft_address': 'str',
}, total=False)

EmojiType = TypedDict('EmojiType', {
}, total=False)

EmojiTypeEmoji = TypedDict('EmojiTypeEmoji', {
    'type': 'str',
    'emoji': 'str',
}, total=False)

EmojiTypeCustomEmoji = TypedDict('EmojiTypeCustomEmoji', {
    'type': 'str',
    'custom_emoji_id': 'str',
}, total=False)

ChatShareTheme = TypedDict('ChatShareTheme', {
}, total=False)

ChatShareThemeEmoji = TypedDict('ChatShareThemeEmoji', {
    'type': 'str',
    'emojis': 'List[EmojiType]',
    'background_backdrop_id': 'int',
}, total=False)

ChatShareThemeUniqueGift = TypedDict('ChatShareThemeUniqueGift', {
    'type': 'str',
    'gift': 'UniqueGift',
}, total=False)

ChatShareThemeBackdrops = TypedDict('ChatShareThemeBackdrops', {
    'backdrops': 'List[ChatShareThemeBackdrop]',
}, total=False)

ChatShareThemeBackdrop = TypedDict('ChatShareThemeBackdrop', {
    'id': 'int',
    'name': 'str',
    'colors': 'UniqueGiftBackdropColors',
}, total=False)

LocationAddress = TypedDict('LocationAddress', {
    'country_code': 'str',
    'state': 'str',
    'city': 'str',
    'street': 'str',
}, total=False)

StoryAreaType = TypedDict('StoryAreaType', {
}, total=False)

StoryAreaTypeLocation = TypedDict('StoryAreaTypeLocation', {
    'type': 'str',
    'latitude': 'float',
    'longitude': 'float',
    'address': 'LocationAddress',
}, total=False)

StoryAreaTypeSuggestedReaction = TypedDict('StoryAreaTypeSuggestedReaction', {
    'type': 'str',
    'reaction_type': 'ReactionType',
    'is_dark': 'bool',
    'is_flipped': 'bool',
}, total=False)

StoryAreaTypeLink = TypedDict('StoryAreaTypeLink', {
    'type': 'str',
    'url': 'str',
}, total=False)

StoryAreaTypeWeather = TypedDict('StoryAreaTypeWeather', {
    'type': 'str',
    'temperature': 'float',
    'emoji': 'str',
    'background_color': 'int',
}, total=False)

StoryAreaTypeUniqueGift = TypedDict('StoryAreaTypeUniqueGift', {
    'type': 'str',
    'name': 'str',
}, total=False)

StoryArea = TypedDict('StoryArea', {
    'position': 'AreaPosition',
    'type': 'StoryAreaType',
}, total=False)

ChatLocation = TypedDict('ChatLocation', {
    'location': 'Location',
    'address': 'str',
}, total=False)

ReactionType = TypedDict('ReactionType', {
}, total=False)

ReactionTypeEmoji = TypedDict('ReactionTypeEmoji', {
    'type': 'str',
    'emoji': 'str',
}, total=False)

ReactionTypeCustomEmoji = TypedDict('ReactionTypeCustomEmoji', {
    'type': 'str',
    'custom_emoji_id': 'str',
}, total=False)

ReactionTypePaid = TypedDict('ReactionTypePaid', {
    'type': 'str',
}, total=False)

ReactionCount = TypedDict('ReactionCount', {
    'type': 'ReactionType',
    'total_count': 'int',
}, total=False)

MessageReactionUpdated = TypedDict('MessageReactionUpdated', {
    'chat': 'Chat',
    'message_id': 'int',
    'user': 'User',
    'actor_chat': 'Chat',
    'date': 'int',
    'old_reaction': 'List[ReactionType]',
    'new_reaction': 'List[ReactionType]',
}, total=False)

MessageReactionCountUpdated = TypedDict('MessageReactionCountUpdated', {
    'chat': 'Chat',
    'message_id': 'int',
    'date': 'int',
    'reactions': 'List[ReactionCount]',
}, total=False)

ForumTopic = TypedDict('ForumTopic', {
    'message_thread_id': 'int',
    'name': 'str',
    'icon_color': 'int',
    'icon_custom_emoji_id': 'str',
    'is_name_implicit': 'bool',
}, total=False)

GiftBackground = TypedDict('GiftBackground', {
    'center_color': 'int',
    'edge_color': 'int',
    'text_color': 'int',
}, total=False)

Gift = TypedDict('Gift', {
    'id': 'str',
    'sticker': 'Sticker',
    'star_count': 'int',
    'upgrade_star_count': 'int',
    'is_premium': 'bool',
    'has_colors': 'bool',
    'total_count': 'int',
    'remaining_count': 'int',
    'personal_total_count': 'int',
    'personal_remaining_count': 'int',
    'background': 'GiftBackground',
    'unique_gift_variant_count': 'int',
    'publisher_chat': 'Chat',
}, total=False)

Gifts = TypedDict('Gifts', {
    'gifts': 'List[Gift]',
}, total=False)

UniqueGiftModel = TypedDict('UniqueGiftModel', {
    'name': 'str',
    'sticker': 'Sticker',
    'rarity_per_mille': 'int',
    'rarity': 'str',
}, total=False)

UniqueGiftSymbol = TypedDict('UniqueGiftSymbol', {
    'name': 'str',
    'sticker': 'Sticker',
    'rarity_per_mille': 'int',
}, total=False)

UniqueGiftBackdropColors = TypedDict('UniqueGiftBackdropColors', {
    'center_color': 'int',
    'edge_color': 'int',
    'symbol_color': 'int',
    'text_color': 'int',
}, total=False)

UniqueGiftBackdrop = TypedDict('UniqueGiftBackdrop', {
    'name': 'str',
    'colors': 'UniqueGiftBackdropColors',
    'rarity_per_mille': 'int',
}, total=False)

UniqueGiftColors = TypedDict('UniqueGiftColors', {
    'model_custom_emoji_id': 'str',
    'symbol_custom_emoji_id': 'str',
    'light_theme_main_color': 'int',
    'light_theme_other_colors': 'List[int]',
    'dark_theme_main_color': 'int',
    'dark_theme_other_colors': 'List[int]',
}, total=False)

UniqueGift = TypedDict('UniqueGift', {
    'gift_id': 'str',
    'base_name': 'str',
    'name': 'str',
    'number': 'int',
    'model': 'UniqueGiftModel',
    'symbol': 'UniqueGiftSymbol',
    'backdrop': 'UniqueGiftBackdrop',
    'is_premium': 'bool',
    'is_burned': 'bool',
    'is_from_blockchain': 'bool',
    'colors': 'UniqueGiftColors',
    'publisher_chat': 'Chat',
}, total=False)

GiftInfo = TypedDict('GiftInfo', {
    'gift': 'Gift',
    'owned_gift_id': 'str',
    'convert_star_count': 'int',
    'prepaid_upgrade_star_count': 'int',
    'is_upgrade_separate': 'bool',
    'can_be_upgraded': 'bool',
    'text': 'str',
    'entities': 'List[MessageEntity]',
    'is_private': 'bool',
    'unique_gift_number': 'int',
}, total=False)

UniqueGiftInfo = TypedDict('UniqueGiftInfo', {
    'gift': 'UniqueGift',
    'origin': 'str',
    'text': 'str',
    'entities': 'List[MessageEntity]',
    'is_private': 'bool',
    'last_resale_currency': 'str',
    'last_resale_amount': 'int',
    'owned_gift_id': 'str',
    'transfer_star_count': 'int',
    'next_transfer_date': 'int',
}, total=False)

OwnedGift = TypedDict('OwnedGift', {
}, total=False)

OwnedGiftRegular = TypedDict('OwnedGiftRegular', {
    'type': 'str',
    'gift': 'Gift',
    'owned_gift_id': 'str',
    'sender_user': 'User',
    'send_date': 'int',
    'text': 'str',
    'entities': 'List[MessageEntity]',
    'is_private': 'bool',
    'is_saved': 'bool',
    'can_be_upgraded': 'bool',
    'was_refunded': 'bool',
    'convert_star_count': 'int',
    'prepaid_upgrade_star_count': 'int',
    'is_upgrade_separate': 'bool',
    'unique_gift_number': 'int',
}, total=False)

OwnedGiftUnique = TypedDict('OwnedGiftUnique', {
    'type': 'str',
    'gift': 'UniqueGift',
    'owned_gift_id': 'str',
    'sender_user': 'User',
    'send_date': 'int',
    'is_saved': 'bool',
    'can_be_transferred': 'bool',
    'transfer_star_count': 'int',
    'next_transfer_date': 'int',
}, total=False)

OwnedGifts = TypedDict('OwnedGifts', {
    'total_count': 'int',
    'gifts': 'List[OwnedGift]',
    'next_offset': 'str',
}, total=False)

BotAccessSettings = TypedDict('BotAccessSettings', {
    'is_access_restricted': 'bool',
    'added_users': 'List[User]',
}, total=False)

AcceptedGiftTypes = TypedDict('AcceptedGiftTypes', {
    'unlimited_gifts': 'bool',
    'limited_gifts': 'bool',
    'unique_gifts': 'bool',
    'premium_subscription': 'bool',
    'gifts_from_channels': 'bool',
}, total=False)

StarAmount = TypedDict('StarAmount', {
    'amount': 'int',
    'nanostar_amount': 'int',
}, total=False)

BotCommand = TypedDict('BotCommand', {
    'command': 'str',
    'description': 'str',
    'is_ephemeral': 'bool',
}, total=False)

BotCommandScope = TypedDict('BotCommandScope', {
}, total=False)

BotCommandScopeDefault = TypedDict('BotCommandScopeDefault', {
    'type': 'str',
}, total=False)

BotCommandScopeAllPrivateChats = TypedDict('BotCommandScopeAllPrivateChats', {
    'type': 'str',
}, total=False)

BotCommandScopeAllGroupChats = TypedDict('BotCommandScopeAllGroupChats', {
    'type': 'str',
}, total=False)

BotCommandScopeAllChatAdministrators = TypedDict('BotCommandScopeAllChatAdministrators', {
    'type': 'str',
}, total=False)

BotCommandScopeChat = TypedDict('BotCommandScopeChat', {
    'type': 'str',
    'chat_id': 'Union[int, str]',
}, total=False)

BotCommandScopeChatAdministrators = TypedDict('BotCommandScopeChatAdministrators', {
    'type': 'str',
    'chat_id': 'Union[int, str]',
}, total=False)

BotCommandScopeChatMember = TypedDict('BotCommandScopeChatMember', {
    'type': 'str',
    'chat_id': 'Union[int, str]',
    'user_id': 'int',
}, total=False)

BotName = TypedDict('BotName', {
    'name': 'str',
}, total=False)

BotDescription = TypedDict('BotDescription', {
    'description': 'str',
}, total=False)

BotShortDescription = TypedDict('BotShortDescription', {
    'short_description': 'str',
}, total=False)

MenuButton = TypedDict('MenuButton', {
}, total=False)

MenuButtonCommands = TypedDict('MenuButtonCommands', {
    'type': 'str',
}, total=False)

MenuButtonWebApp = TypedDict('MenuButtonWebApp', {
    'type': 'str',
    'text': 'str',
    'web_app': 'WebAppInfo',
}, total=False)

MenuButtonDefault = TypedDict('MenuButtonDefault', {
    'type': 'str',
}, total=False)

ChatBoostSource = TypedDict('ChatBoostSource', {
}, total=False)

ChatBoostSourcePremium = TypedDict('ChatBoostSourcePremium', {
    'source': 'str',
    'user': 'User',
}, total=False)

ChatBoostSourceGiftCode = TypedDict('ChatBoostSourceGiftCode', {
    'source': 'str',
    'user': 'User',
}, total=False)

ChatBoostSourceGiveaway = TypedDict('ChatBoostSourceGiveaway', {
    'source': 'str',
    'giveaway_message_id': 'int',
    'user': 'User',
    'prize_star_count': 'int',
    'is_unclaimed': 'bool',
}, total=False)

ChatBoost = TypedDict('ChatBoost', {
    'boost_id': 'str',
    'add_date': 'int',
    'expiration_date': 'int',
    'source': 'ChatBoostSource',
}, total=False)

ChatBoostUpdated = TypedDict('ChatBoostUpdated', {
    'chat': 'Chat',
    'boost': 'ChatBoost',
}, total=False)

ChatBoostRemoved = TypedDict('ChatBoostRemoved', {
    'chat': 'Chat',
    'boost_id': 'str',
    'remove_date': 'int',
    'source': 'ChatBoostSource',
}, total=False)

ChatOwnerLeft = TypedDict('ChatOwnerLeft', {
    'new_owner': 'User',
}, total=False)

ChatOwnerChanged = TypedDict('ChatOwnerChanged', {
    'new_owner': 'User',
}, total=False)

UserChatBoosts = TypedDict('UserChatBoosts', {
    'boosts': 'List[ChatBoost]',
}, total=False)

BusinessBotRights = TypedDict('BusinessBotRights', {
    'can_reply': 'bool',
    'can_read_messages': 'bool',
    'can_delete_sent_messages': 'bool',
    'can_delete_all_messages': 'bool',
    'can_edit_name': 'bool',
    'can_edit_bio': 'bool',
    'can_edit_profile_photo': 'bool',
    'can_edit_username': 'bool',
    'can_change_gift_settings': 'bool',
    'can_view_gifts_and_stars': 'bool',
    'can_convert_gifts_to_stars': 'bool',
    'can_transfer_and_upgrade_gifts': 'bool',
    'can_transfer_stars': 'bool',
    'can_manage_stories': 'bool',
}, total=False)

BusinessConnection = TypedDict('BusinessConnection', {
    'id': 'str',
    'user': 'User',
    'user_chat_id': 'int',
    'date': 'int',
    'rights': 'BusinessBotRights',
    'is_enabled': 'bool',
}, total=False)

BusinessMessagesDeleted = TypedDict('BusinessMessagesDeleted', {
    'business_connection_id': 'str',
    'chat': 'Chat',
    'message_ids': 'List[int]',
}, total=False)

SentWebAppMessage = TypedDict('SentWebAppMessage', {
    'inline_message_id': 'str',
}, total=False)

SentGuestMessage = TypedDict('SentGuestMessage', {
    'inline_message_id': 'str',
}, total=False)

PreparedInlineMessage = TypedDict('PreparedInlineMessage', {
    'id': 'str',
    'expiration_date': 'int',
}, total=False)

PreparedKeyboardButton = TypedDict('PreparedKeyboardButton', {
    'id': 'str',
}, total=False)

ResponseParameters = TypedDict('ResponseParameters', {
    'migrate_to_chat_id': 'int',
    'retry_after': 'int',
}, total=False)

InputMedia = TypedDict('InputMedia', {
}, total=False)

InputMediaAnimation = TypedDict('InputMediaAnimation', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'thumbnail': 'Union[str, _InputFile]',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
    'has_spoiler': 'bool',
}, total=False)

InputMediaAudio = TypedDict('InputMediaAudio', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'thumbnail': 'Union[str, _InputFile]',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'duration': 'int',
    'performer': 'str',
    'title': 'str',
}, total=False)

InputMediaDocument = TypedDict('InputMediaDocument', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'thumbnail': 'Union[str, _InputFile]',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'disable_content_type_detection': 'bool',
}, total=False)

InputMediaLink = TypedDict('InputMediaLink', {
    'type': 'str',
    'url': 'str',
}, total=False)

InputMediaLivePhoto = TypedDict('InputMediaLivePhoto', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'photo': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'has_spoiler': 'bool',
}, total=False)

InputMediaLocation = TypedDict('InputMediaLocation', {
    'type': 'str',
    'latitude': 'float',
    'longitude': 'float',
    'horizontal_accuracy': 'float',
}, total=False)

InputMediaPhoto = TypedDict('InputMediaPhoto', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'has_spoiler': 'bool',
}, total=False)

InputMediaSticker = TypedDict('InputMediaSticker', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'emoji': 'str',
}, total=False)

InputMediaVenue = TypedDict('InputMediaVenue', {
    'type': 'str',
    'latitude': 'float',
    'longitude': 'float',
    'title': 'str',
    'address': 'str',
    'foursquare_id': 'str',
    'foursquare_type': 'str',
    'google_place_id': 'str',
    'google_place_type': 'str',
}, total=False)

InputMediaVideo = TypedDict('InputMediaVideo', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'thumbnail': 'Union[str, _InputFile]',
    'cover': 'Union[str, _InputFile]',
    'start_timestamp': 'int',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
    'supports_streaming': 'bool',
    'has_spoiler': 'bool',
}, total=False)

InputMediaVoiceNote = TypedDict('InputMediaVoiceNote', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'duration': 'int',
}, total=False)

InputFile = TypedDict('InputFile', {
}, total=False)

InputPaidMedia = TypedDict('InputPaidMedia', {
}, total=False)

InputPaidMediaLivePhoto = TypedDict('InputPaidMediaLivePhoto', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'photo': 'str',
}, total=False)

InputPaidMediaPhoto = TypedDict('InputPaidMediaPhoto', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
}, total=False)

InputPaidMediaVideo = TypedDict('InputPaidMediaVideo', {
    'type': 'str',
    'media': 'Union[str, _InputFile]',
    'thumbnail': 'Union[str, _InputFile]',
    'cover': 'Union[str, _InputFile]',
    'start_timestamp': 'int',
    'width': 'int',
    'height': 'int',
    'duration': 'int',
    'supports_streaming': 'bool',
}, total=False)

InputProfilePhoto = TypedDict('InputProfilePhoto', {
}, total=False)

InputProfilePhotoStatic = TypedDict('InputProfilePhotoStatic', {
    'type': 'str',
    'photo': 'str',
}, total=False)

InputProfilePhotoAnimated = TypedDict('InputProfilePhotoAnimated', {
    'type': 'str',
    'animation': 'str',
    'main_frame_timestamp': 'float',
}, total=False)

InputStoryContent = TypedDict('InputStoryContent', {
}, total=False)

InputStoryContentPhoto = TypedDict('InputStoryContentPhoto', {
    'type': 'str',
    'photo': 'str',
}, total=False)

InputStoryContentVideo = TypedDict('InputStoryContentVideo', {
    'type': 'str',
    'video': 'str',
    'duration': 'float',
    'cover_frame_timestamp': 'float',
    'is_animation': 'bool',
}, total=False)

Sticker = TypedDict('Sticker', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'type': 'str',
    'width': 'int',
    'height': 'int',
    'is_animated': 'bool',
    'is_video': 'bool',
    'thumbnail': 'PhotoSize',
    'emoji': 'str',
    'set_name': 'str',
    'premium_animation': 'File',
    'mask_position': 'MaskPosition',
    'custom_emoji_id': 'str',
    'needs_repainting': 'bool',
    'file_size': 'int',
}, total=False)

StickerSet = TypedDict('StickerSet', {
    'name': 'str',
    'title': 'str',
    'sticker_type': 'str',
    'stickers': 'List[Sticker]',
    'thumbnail': 'PhotoSize',
}, total=False)

MaskPosition = TypedDict('MaskPosition', {
    'point': 'str',
    'x_shift': 'float',
    'y_shift': 'float',
    'scale': 'float',
}, total=False)

InputSticker = TypedDict('InputSticker', {
    'sticker': 'str',
    'format': 'str',
    'emoji_list': 'List[str]',
    'mask_position': 'MaskPosition',
    'keywords': 'List[str]',
}, total=False)

RichMessage = TypedDict('RichMessage', {
    'blocks': 'List[RichBlock]',
    'is_rtl': 'bool',
}, total=False)

InputRichMessage = TypedDict('InputRichMessage', {
    'blocks': 'List[InputRichBlock]',
    'html': 'str',
    'markdown': 'str',
    'media': 'List[InputRichMessageMedia]',
    'is_rtl': 'bool',
    'skip_entity_detection': 'bool',
}, total=False)

InputRichMessageMedia = TypedDict('InputRichMessageMedia', {
    'id': 'str',
    'media': 'Union[InputMediaAnimation, InputMediaAudio, InputMediaDocument, InputMediaPhoto, InputMediaVideo, InputMediaVoiceNote]',
}, total=False)

RichMessageButton = TypedDict('RichMessageButton', {
    'text': 'RichText',
    'style': 'str',
    'url': 'str',
    'callback_data': 'str',
    'web_app': 'WebAppInfo',
    'login_url': 'LoginUrl',
    'switch_inline_query': 'str',
    'switch_inline_query_current_chat': 'str',
    'switch_inline_query_chosen_chat': 'SwitchInlineQueryChosenChat',
    'copy_text': 'CopyTextButton',
    'disabled': 'DisabledButton',
}, total=False)

RichText = TypedDict('RichText', {
}, total=False)

RichTextBold = TypedDict('RichTextBold', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextItalic = TypedDict('RichTextItalic', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextUnderline = TypedDict('RichTextUnderline', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextStrikethrough = TypedDict('RichTextStrikethrough', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextSpoiler = TypedDict('RichTextSpoiler', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextDateTime = TypedDict('RichTextDateTime', {
    'type': 'str',
    'text': 'RichText',
    'unix_time': 'int',
    'date_time_format': 'str',
}, total=False)

RichTextTextMention = TypedDict('RichTextTextMention', {
    'type': 'str',
    'text': 'RichText',
    'user': 'User',
}, total=False)

RichTextSubscript = TypedDict('RichTextSubscript', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextSuperscript = TypedDict('RichTextSuperscript', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextMarked = TypedDict('RichTextMarked', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextCode = TypedDict('RichTextCode', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichTextCustomEmoji = TypedDict('RichTextCustomEmoji', {
    'type': 'str',
    'custom_emoji_id': 'str',
    'alternative_text': 'str',
}, total=False)

RichTextMathematicalExpression = TypedDict('RichTextMathematicalExpression', {
    'type': 'str',
    'expression': 'str',
}, total=False)

RichTextUrl = TypedDict('RichTextUrl', {
    'type': 'str',
    'text': 'RichText',
    'url': 'str',
}, total=False)

RichTextEmailAddress = TypedDict('RichTextEmailAddress', {
    'type': 'str',
    'text': 'RichText',
    'email_address': 'str',
}, total=False)

RichTextPhoneNumber = TypedDict('RichTextPhoneNumber', {
    'type': 'str',
    'text': 'RichText',
    'phone_number': 'str',
}, total=False)

RichTextBankCardNumber = TypedDict('RichTextBankCardNumber', {
    'type': 'str',
    'text': 'RichText',
    'bank_card_number': 'str',
}, total=False)

RichTextTonAddress = TypedDict('RichTextTonAddress', {
    'type': 'str',
    'text': 'RichText',
    'address': 'str',
}, total=False)

RichTextMention = TypedDict('RichTextMention', {
    'type': 'str',
    'text': 'RichText',
    'username': 'str',
}, total=False)

RichTextHashtag = TypedDict('RichTextHashtag', {
    'type': 'str',
    'text': 'RichText',
    'hashtag': 'str',
}, total=False)

RichTextCashtag = TypedDict('RichTextCashtag', {
    'type': 'str',
    'text': 'RichText',
    'cashtag': 'str',
}, total=False)

RichTextBotCommand = TypedDict('RichTextBotCommand', {
    'type': 'str',
    'text': 'RichText',
    'bot_command': 'str',
}, total=False)

RichTextButton = TypedDict('RichTextButton', {
    'type': 'str',
    'button': 'RichMessageButton',
}, total=False)

RichTextAnchor = TypedDict('RichTextAnchor', {
    'type': 'str',
    'name': 'str',
}, total=False)

RichTextAnchorLink = TypedDict('RichTextAnchorLink', {
    'type': 'str',
    'text': 'RichText',
    'anchor_name': 'str',
}, total=False)

RichTextReference = TypedDict('RichTextReference', {
    'type': 'str',
    'text': 'RichText',
    'name': 'str',
}, total=False)

RichTextReferenceLink = TypedDict('RichTextReferenceLink', {
    'type': 'str',
    'text': 'RichText',
    'reference_name': 'str',
}, total=False)

RichBlockCaption = TypedDict('RichBlockCaption', {
    'text': 'RichText',
    'credit': 'RichText',
}, total=False)

RichBlockTableCell = TypedDict('RichBlockTableCell', {
    'text': 'RichText',
    'is_header': 'bool',
    'colspan': 'int',
    'rowspan': 'int',
    'align': 'str',
    'valign': 'str',
}, total=False)

RichBlockListItem = TypedDict('RichBlockListItem', {
    'label': 'str',
    'blocks': 'List[RichBlock]',
    'has_checkbox': 'bool',
    'is_checked': 'bool',
    'value': 'int',
    'type': 'str',
}, total=False)

RichBlock = TypedDict('RichBlock', {
}, total=False)

RichBlockParagraph = TypedDict('RichBlockParagraph', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichBlockSectionHeading = TypedDict('RichBlockSectionHeading', {
    'type': 'str',
    'text': 'RichText',
    'size': 'int',
}, total=False)

RichBlockPreformatted = TypedDict('RichBlockPreformatted', {
    'type': 'str',
    'text': 'RichText',
    'language': 'str',
}, total=False)

RichBlockFooter = TypedDict('RichBlockFooter', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

RichBlockDivider = TypedDict('RichBlockDivider', {
    'type': 'str',
}, total=False)

RichBlockMathematicalExpression = TypedDict('RichBlockMathematicalExpression', {
    'type': 'str',
    'expression': 'str',
}, total=False)

RichBlockAnchor = TypedDict('RichBlockAnchor', {
    'type': 'str',
    'name': 'str',
}, total=False)

RichBlockList = TypedDict('RichBlockList', {
    'type': 'str',
    'items': 'List[RichBlockListItem]',
}, total=False)

RichBlockBlockQuotation = TypedDict('RichBlockBlockQuotation', {
    'type': 'str',
    'blocks': 'List[RichBlock]',
    'credit': 'RichText',
}, total=False)

RichBlockExpandableBlockQuotation = TypedDict('RichBlockExpandableBlockQuotation', {
    'type': 'str',
    'blocks': 'List[RichBlock]',
    'credit': 'RichText',
}, total=False)

RichBlockPullQuotation = TypedDict('RichBlockPullQuotation', {
    'type': 'str',
    'text': 'RichText',
    'credit': 'RichText',
}, total=False)

RichBlockCollage = TypedDict('RichBlockCollage', {
    'type': 'str',
    'blocks': 'List[RichBlock]',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockSlideshow = TypedDict('RichBlockSlideshow', {
    'type': 'str',
    'blocks': 'List[RichBlock]',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockTable = TypedDict('RichBlockTable', {
    'type': 'str',
    'cells': 'List[List[RichBlockTableCell]]',
    'is_bordered': 'bool',
    'is_striped': 'bool',
    'is_compact': 'bool',
    'caption': 'RichText',
}, total=False)

RichBlockDetails = TypedDict('RichBlockDetails', {
    'type': 'str',
    'summary': 'RichText',
    'blocks': 'List[RichBlock]',
    'is_open': 'bool',
}, total=False)

RichBlockMap = TypedDict('RichBlockMap', {
    'type': 'str',
    'location': 'Location',
    'zoom': 'int',
    'width': 'int',
    'height': 'int',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockButtons = TypedDict('RichBlockButtons', {
    'type': 'str',
    'buttons': 'List[RichMessageButton]',
    'align': 'str',
}, total=False)

RichBlockAnimation = TypedDict('RichBlockAnimation', {
    'type': 'str',
    'animation': 'Animation',
    'has_spoiler': 'bool',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockAudio = TypedDict('RichBlockAudio', {
    'type': 'str',
    'audio': 'Audio',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockDocument = TypedDict('RichBlockDocument', {
    'type': 'str',
    'document': 'Document',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockPhoto = TypedDict('RichBlockPhoto', {
    'type': 'str',
    'photo': 'List[PhotoSize]',
    'has_spoiler': 'bool',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockVideo = TypedDict('RichBlockVideo', {
    'type': 'str',
    'video': 'Video',
    'has_spoiler': 'bool',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockVoiceNote = TypedDict('RichBlockVoiceNote', {
    'type': 'str',
    'voice_note': 'Voice',
    'caption': 'RichBlockCaption',
}, total=False)

RichBlockThinking = TypedDict('RichBlockThinking', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

InputRichBlockListItem = TypedDict('InputRichBlockListItem', {
    'blocks': 'List[InputRichBlock]',
    'has_checkbox': 'bool',
    'is_checked': 'bool',
    'value': 'int',
    'type': 'str',
}, total=False)

InputRichBlock = TypedDict('InputRichBlock', {
}, total=False)

InputRichBlockParagraph = TypedDict('InputRichBlockParagraph', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

InputRichBlockSectionHeading = TypedDict('InputRichBlockSectionHeading', {
    'type': 'str',
    'text': 'RichText',
    'size': 'int',
}, total=False)

InputRichBlockPreformatted = TypedDict('InputRichBlockPreformatted', {
    'type': 'str',
    'text': 'RichText',
    'language': 'str',
}, total=False)

InputRichBlockFooter = TypedDict('InputRichBlockFooter', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

InputRichBlockDivider = TypedDict('InputRichBlockDivider', {
    'type': 'str',
}, total=False)

InputRichBlockMathematicalExpression = TypedDict('InputRichBlockMathematicalExpression', {
    'type': 'str',
    'expression': 'str',
}, total=False)

InputRichBlockAnchor = TypedDict('InputRichBlockAnchor', {
    'type': 'str',
    'name': 'str',
}, total=False)

InputRichBlockList = TypedDict('InputRichBlockList', {
    'type': 'str',
    'items': 'List[InputRichBlockListItem]',
}, total=False)

InputRichBlockBlockQuotation = TypedDict('InputRichBlockBlockQuotation', {
    'type': 'str',
    'blocks': 'List[InputRichBlock]',
    'credit': 'RichText',
}, total=False)

InputRichBlockExpandableBlockQuotation = TypedDict('InputRichBlockExpandableBlockQuotation', {
    'type': 'str',
    'blocks': 'List[InputRichBlock]',
    'credit': 'RichText',
}, total=False)

InputRichBlockPullQuotation = TypedDict('InputRichBlockPullQuotation', {
    'type': 'str',
    'text': 'RichText',
    'credit': 'RichText',
}, total=False)

InputRichBlockCollage = TypedDict('InputRichBlockCollage', {
    'type': 'str',
    'blocks': 'List[InputRichBlock]',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockSlideshow = TypedDict('InputRichBlockSlideshow', {
    'type': 'str',
    'blocks': 'List[InputRichBlock]',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockTable = TypedDict('InputRichBlockTable', {
    'type': 'str',
    'cells': 'List[List[RichBlockTableCell]]',
    'is_bordered': 'bool',
    'is_striped': 'bool',
    'is_compact': 'bool',
    'caption': 'RichText',
}, total=False)

InputRichBlockDetails = TypedDict('InputRichBlockDetails', {
    'type': 'str',
    'summary': 'RichText',
    'blocks': 'List[InputRichBlock]',
    'is_open': 'bool',
}, total=False)

InputRichBlockMap = TypedDict('InputRichBlockMap', {
    'type': 'str',
    'location': 'Location',
    'zoom': 'int',
    'width': 'int',
    'height': 'int',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockButtons = TypedDict('InputRichBlockButtons', {
    'type': 'str',
    'buttons': 'List[RichMessageButton]',
    'align': 'str',
}, total=False)

InputRichBlockAnimation = TypedDict('InputRichBlockAnimation', {
    'type': 'str',
    'animation': 'InputMediaAnimation',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockAudio = TypedDict('InputRichBlockAudio', {
    'type': 'str',
    'audio': 'InputMediaAudio',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockDocument = TypedDict('InputRichBlockDocument', {
    'type': 'str',
    'document': 'InputMediaDocument',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockPhoto = TypedDict('InputRichBlockPhoto', {
    'type': 'str',
    'photo': 'InputMediaPhoto',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockVideo = TypedDict('InputRichBlockVideo', {
    'type': 'str',
    'video': 'InputMediaVideo',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockVoiceNote = TypedDict('InputRichBlockVoiceNote', {
    'type': 'str',
    'voice_note': 'InputMediaVoiceNote',
    'caption': 'RichBlockCaption',
}, total=False)

InputRichBlockThinking = TypedDict('InputRichBlockThinking', {
    'type': 'str',
    'text': 'RichText',
}, total=False)

InlineQuery = TypedDict('InlineQuery', {
    'id': 'str',
    'from': 'User',
    'query': 'str',
    'offset': 'str',
    'chat_type': 'str',
    'location': 'Location',
}, total=False)

InlineQueryResultsButton = TypedDict('InlineQueryResultsButton', {
    'text': 'str',
    'web_app': 'WebAppInfo',
    'start_parameter': 'str',
}, total=False)

InlineQueryResult = TypedDict('InlineQueryResult', {
}, total=False)

InlineQueryResultArticle = TypedDict('InlineQueryResultArticle', {
    'type': 'str',
    'id': 'str',
    'title': 'str',
    'input_message_content': 'InputMessageContent',
    'reply_markup': 'InlineKeyboardMarkup',
    'url': 'str',
    'description': 'str',
    'thumbnail_url': 'str',
    'thumbnail_width': 'int',
    'thumbnail_height': 'int',
}, total=False)

InlineQueryResultPhoto = TypedDict('InlineQueryResultPhoto', {
    'type': 'str',
    'id': 'str',
    'photo_url': 'str',
    'thumbnail_url': 'str',
    'photo_width': 'int',
    'photo_height': 'int',
    'title': 'str',
    'description': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultGif = TypedDict('InlineQueryResultGif', {
    'type': 'str',
    'id': 'str',
    'gif_url': 'str',
    'gif_width': 'int',
    'gif_height': 'int',
    'gif_duration': 'int',
    'thumbnail_url': 'str',
    'thumbnail_mime_type': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultMpeg4Gif = TypedDict('InlineQueryResultMpeg4Gif', {
    'type': 'str',
    'id': 'str',
    'mpeg4_url': 'str',
    'mpeg4_width': 'int',
    'mpeg4_height': 'int',
    'mpeg4_duration': 'int',
    'thumbnail_url': 'str',
    'thumbnail_mime_type': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultVideo = TypedDict('InlineQueryResultVideo', {
    'type': 'str',
    'id': 'str',
    'video_url': 'str',
    'mime_type': 'str',
    'thumbnail_url': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'video_width': 'int',
    'video_height': 'int',
    'video_duration': 'int',
    'description': 'str',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultAudio = TypedDict('InlineQueryResultAudio', {
    'type': 'str',
    'id': 'str',
    'audio_url': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'performer': 'str',
    'audio_duration': 'int',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultVoice = TypedDict('InlineQueryResultVoice', {
    'type': 'str',
    'id': 'str',
    'voice_url': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'voice_duration': 'int',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultDocument = TypedDict('InlineQueryResultDocument', {
    'type': 'str',
    'id': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'document_url': 'str',
    'mime_type': 'str',
    'description': 'str',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
    'thumbnail_url': 'str',
    'thumbnail_width': 'int',
    'thumbnail_height': 'int',
}, total=False)

InlineQueryResultLocation = TypedDict('InlineQueryResultLocation', {
    'type': 'str',
    'id': 'str',
    'latitude': 'float',
    'longitude': 'float',
    'title': 'str',
    'horizontal_accuracy': 'float',
    'live_period': 'int',
    'heading': 'int',
    'proximity_alert_radius': 'int',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
    'thumbnail_url': 'str',
    'thumbnail_width': 'int',
    'thumbnail_height': 'int',
}, total=False)

InlineQueryResultVenue = TypedDict('InlineQueryResultVenue', {
    'type': 'str',
    'id': 'str',
    'latitude': 'float',
    'longitude': 'float',
    'title': 'str',
    'address': 'str',
    'foursquare_id': 'str',
    'foursquare_type': 'str',
    'google_place_id': 'str',
    'google_place_type': 'str',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
    'thumbnail_url': 'str',
    'thumbnail_width': 'int',
    'thumbnail_height': 'int',
}, total=False)

InlineQueryResultContact = TypedDict('InlineQueryResultContact', {
    'type': 'str',
    'id': 'str',
    'phone_number': 'str',
    'first_name': 'str',
    'last_name': 'str',
    'vcard': 'str',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
    'thumbnail_url': 'str',
    'thumbnail_width': 'int',
    'thumbnail_height': 'int',
}, total=False)

InlineQueryResultGame = TypedDict('InlineQueryResultGame', {
    'type': 'str',
    'id': 'str',
    'game_short_name': 'str',
    'reply_markup': 'InlineKeyboardMarkup',
}, total=False)

InlineQueryResultCachedPhoto = TypedDict('InlineQueryResultCachedPhoto', {
    'type': 'str',
    'id': 'str',
    'photo_file_id': 'str',
    'title': 'str',
    'description': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedGif = TypedDict('InlineQueryResultCachedGif', {
    'type': 'str',
    'id': 'str',
    'gif_file_id': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedMpeg4Gif = TypedDict('InlineQueryResultCachedMpeg4Gif', {
    'type': 'str',
    'id': 'str',
    'mpeg4_file_id': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedSticker = TypedDict('InlineQueryResultCachedSticker', {
    'type': 'str',
    'id': 'str',
    'sticker_file_id': 'str',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedDocument = TypedDict('InlineQueryResultCachedDocument', {
    'type': 'str',
    'id': 'str',
    'title': 'str',
    'document_file_id': 'str',
    'description': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedVideo = TypedDict('InlineQueryResultCachedVideo', {
    'type': 'str',
    'id': 'str',
    'video_file_id': 'str',
    'title': 'str',
    'description': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedVoice = TypedDict('InlineQueryResultCachedVoice', {
    'type': 'str',
    'id': 'str',
    'voice_file_id': 'str',
    'title': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InlineQueryResultCachedAudio = TypedDict('InlineQueryResultCachedAudio', {
    'type': 'str',
    'id': 'str',
    'audio_file_id': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'reply_markup': 'InlineKeyboardMarkup',
    'input_message_content': 'InputMessageContent',
}, total=False)

InputMessageContent = TypedDict('InputMessageContent', {
}, total=False)

InputTextMessageContent = TypedDict('InputTextMessageContent', {
    'message_text': 'str',
    'parse_mode': 'str',
    'entities': 'List[MessageEntity]',
    'link_preview_options': 'LinkPreviewOptions',
}, total=False)

InputRichMessageContent = TypedDict('InputRichMessageContent', {
    'rich_message': 'InputRichMessage',
}, total=False)

InputLocationMessageContent = TypedDict('InputLocationMessageContent', {
    'latitude': 'float',
    'longitude': 'float',
    'horizontal_accuracy': 'float',
    'live_period': 'int',
    'heading': 'int',
    'proximity_alert_radius': 'int',
}, total=False)

InputVenueMessageContent = TypedDict('InputVenueMessageContent', {
    'latitude': 'float',
    'longitude': 'float',
    'title': 'str',
    'address': 'str',
    'foursquare_id': 'str',
    'foursquare_type': 'str',
    'google_place_id': 'str',
    'google_place_type': 'str',
}, total=False)

InputContactMessageContent = TypedDict('InputContactMessageContent', {
    'phone_number': 'str',
    'first_name': 'str',
    'last_name': 'str',
    'vcard': 'str',
}, total=False)

InputInvoiceMessageContent = TypedDict('InputInvoiceMessageContent', {
    'title': 'str',
    'description': 'str',
    'payload': 'str',
    'provider_token': 'str',
    'currency': 'str',
    'prices': 'List[LabeledPrice]',
    'max_tip_amount': 'int',
    'suggested_tip_amounts': 'List[int]',
    'provider_data': 'str',
    'photo_url': 'str',
    'photo_size': 'int',
    'photo_width': 'int',
    'photo_height': 'int',
    'need_name': 'bool',
    'need_phone_number': 'bool',
    'need_email': 'bool',
    'need_shipping_address': 'bool',
    'send_phone_number_to_provider': 'bool',
    'send_email_to_provider': 'bool',
    'is_flexible': 'bool',
}, total=False)

InputWidgetMessageContent = TypedDict('InputWidgetMessageContent', {
    'html': 'str',
    'width': 'int',
    'height': 'int',
    'public_data': 'str',
    'chat_data': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
    'allow_queries': 'bool',
    'is_shared': 'bool',
}, total=False)

InputSharedWidgetMessageContent = TypedDict('InputSharedWidgetMessageContent', {
    'widget_id': 'str',
    'chat_data': 'str',
    'caption': 'str',
    'parse_mode': 'str',
    'caption_entities': 'List[MessageEntity]',
    'show_caption_above_media': 'bool',
}, total=False)

ChosenInlineResult = TypedDict('ChosenInlineResult', {
    'result_id': 'str',
    'from': 'User',
    'location': 'Location',
    'inline_message_id': 'str',
    'query': 'str',
}, total=False)

LabeledPrice = TypedDict('LabeledPrice', {
    'label': 'str',
    'amount': 'int',
}, total=False)

Invoice = TypedDict('Invoice', {
    'title': 'str',
    'description': 'str',
    'start_parameter': 'str',
    'currency': 'str',
    'total_amount': 'int',
}, total=False)

ShippingAddress = TypedDict('ShippingAddress', {
    'country_code': 'str',
    'state': 'str',
    'city': 'str',
    'street_line1': 'str',
    'street_line2': 'str',
    'post_code': 'str',
}, total=False)

OrderInfo = TypedDict('OrderInfo', {
    'name': 'str',
    'phone_number': 'str',
    'email': 'str',
    'shipping_address': 'ShippingAddress',
}, total=False)

ShippingOption = TypedDict('ShippingOption', {
    'id': 'str',
    'title': 'str',
    'prices': 'List[LabeledPrice]',
}, total=False)

SuccessfulPayment = TypedDict('SuccessfulPayment', {
    'currency': 'str',
    'total_amount': 'int',
    'invoice_payload': 'str',
    'subscription_expiration_date': 'int',
    'is_recurring': 'bool',
    'is_first_recurring': 'bool',
    'shipping_option_id': 'str',
    'order_info': 'OrderInfo',
    'telegram_payment_charge_id': 'str',
    'provider_payment_charge_id': 'str',
}, total=False)

RefundedPayment = TypedDict('RefundedPayment', {
    'currency': 'str',
    'total_amount': 'int',
    'invoice_payload': 'str',
    'telegram_payment_charge_id': 'str',
    'provider_payment_charge_id': 'str',
}, total=False)

ShippingQuery = TypedDict('ShippingQuery', {
    'id': 'str',
    'from': 'User',
    'invoice_payload': 'str',
    'shipping_address': 'ShippingAddress',
}, total=False)

PreCheckoutQuery = TypedDict('PreCheckoutQuery', {
    'id': 'str',
    'from': 'User',
    'currency': 'str',
    'total_amount': 'int',
    'invoice_payload': 'str',
    'shipping_option_id': 'str',
    'order_info': 'OrderInfo',
}, total=False)

PaidMediaPurchased = TypedDict('PaidMediaPurchased', {
    'from': 'User',
    'paid_media_payload': 'str',
}, total=False)

RevenueWithdrawalState = TypedDict('RevenueWithdrawalState', {
}, total=False)

RevenueWithdrawalStatePending = TypedDict('RevenueWithdrawalStatePending', {
    'type': 'str',
}, total=False)

RevenueWithdrawalStateSucceeded = TypedDict('RevenueWithdrawalStateSucceeded', {
    'type': 'str',
    'date': 'int',
    'url': 'str',
}, total=False)

RevenueWithdrawalStateFailed = TypedDict('RevenueWithdrawalStateFailed', {
    'type': 'str',
}, total=False)

AffiliateInfo = TypedDict('AffiliateInfo', {
    'affiliate_user': 'User',
    'affiliate_chat': 'Chat',
    'commission_per_mille': 'int',
    'amount': 'int',
    'nanostar_amount': 'int',
}, total=False)

TransactionPartner = TypedDict('TransactionPartner', {
}, total=False)

TransactionPartnerUser = TypedDict('TransactionPartnerUser', {
    'type': 'str',
    'transaction_type': 'str',
    'user': 'User',
    'affiliate': 'AffiliateInfo',
    'invoice_payload': 'str',
    'subscription_period': 'int',
    'paid_media': 'List[PaidMedia]',
    'paid_media_payload': 'str',
    'gift': 'Gift',
    'premium_subscription_duration': 'int',
}, total=False)

TransactionPartnerChat = TypedDict('TransactionPartnerChat', {
    'type': 'str',
    'chat': 'Chat',
    'gift': 'Gift',
}, total=False)

TransactionPartnerAffiliateProgram = TypedDict('TransactionPartnerAffiliateProgram', {
    'type': 'str',
    'sponsor_user': 'User',
    'commission_per_mille': 'int',
}, total=False)

TransactionPartnerFragment = TypedDict('TransactionPartnerFragment', {
    'type': 'str',
    'withdrawal_state': 'RevenueWithdrawalState',
}, total=False)

TransactionPartnerTelegramAds = TypedDict('TransactionPartnerTelegramAds', {
    'type': 'str',
}, total=False)

TransactionPartnerTelegramApi = TypedDict('TransactionPartnerTelegramApi', {
    'type': 'str',
    'request_count': 'int',
}, total=False)

TransactionPartnerOther = TypedDict('TransactionPartnerOther', {
    'type': 'str',
}, total=False)

StarTransaction = TypedDict('StarTransaction', {
    'id': 'str',
    'amount': 'int',
    'nanostar_amount': 'int',
    'date': 'int',
    'source': 'TransactionPartner',
    'receiver': 'TransactionPartner',
}, total=False)

StarTransactions = TypedDict('StarTransactions', {
    'transactions': 'List[StarTransaction]',
}, total=False)

PassportData = TypedDict('PassportData', {
    'data': 'List[EncryptedPassportElement]',
    'credentials': 'EncryptedCredentials',
}, total=False)

PassportFile = TypedDict('PassportFile', {
    'file_id': 'str',
    'file_unique_id': 'str',
    'file_size': 'int',
    'file_date': 'int',
}, total=False)

EncryptedPassportElement = TypedDict('EncryptedPassportElement', {
    'type': 'str',
    'data': 'str',
    'phone_number': 'str',
    'email': 'str',
    'files': 'List[PassportFile]',
    'front_side': 'PassportFile',
    'reverse_side': 'PassportFile',
    'selfie': 'PassportFile',
    'translation': 'List[PassportFile]',
    'hash': 'str',
}, total=False)

EncryptedCredentials = TypedDict('EncryptedCredentials', {
    'data': 'str',
    'hash': 'str',
    'secret': 'str',
}, total=False)

PassportElementError = TypedDict('PassportElementError', {
}, total=False)

PassportElementErrorDataField = TypedDict('PassportElementErrorDataField', {
    'source': 'str',
    'type': 'str',
    'field_name': 'str',
    'data_hash': 'str',
    'message': 'str',
}, total=False)

PassportElementErrorFrontSide = TypedDict('PassportElementErrorFrontSide', {
    'source': 'str',
    'type': 'str',
    'file_hash': 'str',
    'message': 'str',
}, total=False)

PassportElementErrorReverseSide = TypedDict('PassportElementErrorReverseSide', {
    'source': 'str',
    'type': 'str',
    'file_hash': 'str',
    'message': 'str',
}, total=False)

PassportElementErrorSelfie = TypedDict('PassportElementErrorSelfie', {
    'source': 'str',
    'type': 'str',
    'file_hash': 'str',
    'message': 'str',
}, total=False)

PassportElementErrorFile = TypedDict('PassportElementErrorFile', {
    'source': 'str',
    'type': 'str',
    'file_hash': 'str',
    'message': 'str',
}, total=False)

PassportElementErrorFiles = TypedDict('PassportElementErrorFiles', {
    'source': 'str',
    'type': 'str',
    'file_hashes': 'List[str]',
    'message': 'str',
}, total=False)

PassportElementErrorTranslationFile = TypedDict('PassportElementErrorTranslationFile', {
    'source': 'str',
    'type': 'str',
    'file_hash': 'str',
    'message': 'str',
}, total=False)

PassportElementErrorTranslationFiles = TypedDict('PassportElementErrorTranslationFiles', {
    'source': 'str',
    'type': 'str',
    'file_hashes': 'List[str]',
    'message': 'str',
}, total=False)

PassportElementErrorUnspecified = TypedDict('PassportElementErrorUnspecified', {
    'source': 'str',
    'type': 'str',
    'element_hash': 'str',
    'message': 'str',
}, total=False)

Game = TypedDict('Game', {
    'title': 'str',
    'description': 'str',
    'photo': 'List[PhotoSize]',
    'text': 'str',
    'text_entities': 'List[MessageEntity]',
    'animation': 'Animation',
}, total=False)

CallbackGame = TypedDict('CallbackGame', {
}, total=False)

GameHighScore = TypedDict('GameHighScore', {
    'position': 'int',
    'user': 'User',
    'score': 'int',
}, total=False)

