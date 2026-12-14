## libcorecrypto.dylib

> `/usr/lib/system/libcorecrypto.dylib`

```diff

-2109.40.22.0.0
-  __TEXT.__text: 0x8c408
+2109.60.7.0.0
+  __TEXT.__text: 0x8c5b8
   __TEXT.__cstring: 0x5a03
   __TEXT.__const: 0x204e8
   __TEXT.__fips_hmacs: 0x20
   __TEXT.__oslogstring: 0x60
-  __TEXT.__unwind_info: 0x1c98
+  __TEXT.__unwind_info: 0x1c90
   __TEXT.__eh_frame: 0x3b0
   __TEXT.__auth_stubs: 0x0
   __DATA_CONST.__const: 0x2108

   - /usr/lib/system/libsystem_platform.dylib
   - /usr/lib/system/libsystem_pthread.dylib
   - /usr/lib/system/libsystem_trace.dylib
-  Functions: 2656
+  Functions: 2654
   Symbols:   2969
   CStrings:  537
 
Functions:
~ _OUTLINED_FUNCTION_0 : 32 -> 20
~ _OUTLINED_FUNCTION_0 : 20 -> 16
~ _OUTLINED_FUNCTION_0 : 16 -> 24
~ _OUTLINED_FUNCTION_0 : 24 -> 16
~ _OUTLINED_FUNCTION_0 : 16 -> 12
~ _OUTLINED_FUNCTION_0 : 12 -> 20
~ _OUTLINED_FUNCTION_0 : 20 -> 16
~ _OUTLINED_FUNCTION_0 : 16 -> 20
~ _OUTLINED_FUNCTION_0 : 20 -> 48
~ _OUTLINED_FUNCTION_0 : 48 -> 68
~ _OUTLINED_FUNCTION_0 : 68 -> 48
- _OUTLINED_FUNCTION_0
~ _OUTLINED_FUNCTION_1 : 32 -> 20
~ _OUTLINED_FUNCTION_1 : 20 -> 12
~ _OUTLINED_FUNCTION_1 : 12 -> 20
~ _OUTLINED_FUNCTION_1 : 20 -> 12
~ _OUTLINED_FUNCTION_1 : 12 -> 24
~ _OUTLINED_FUNCTION_1 : 24 -> 16
~ _OUTLINED_FUNCTION_1 : 16 -> 12
~ _OUTLINED_FUNCTION_1 : 12 -> 20
~ _OUTLINED_FUNCTION_1 : 20 -> 36
~ _OUTLINED_FUNCTION_1 : 36 -> 16
~ _OUTLINED_FUNCTION_1 : 16 -> 28
~ _OUTLINED_FUNCTION_1 : 28 -> 20
~ _OUTLINED_FUNCTION_1 : 20 -> 12
~ _OUTLINED_FUNCTION_1 : 12 -> 48
~ _OUTLINED_FUNCTION_1 : 48 -> 20
~ _OUTLINED_FUNCTION_1 : 20 -> 16
- _OUTLINED_FUNCTION_1
~ _ccder_decode_rsa_pub : 264 -> 292
~ _ccn_add1_ws : 40 -> 44
~ _ccn_write_uint_public_value : 188 -> 192
~ _ccn_write_int_public_value : 104 -> 112
~ _cczp_modn_ws : 376 -> 424
~ _cczp_sqr_default_ws : 148 -> 152
~ _ccn_recode_jsf_init : 136 -> 132
~ _ccec25519_sub_asm_ws : 16 -> 20
~ _ccnistkdf_ctr_hmac : 380 -> 420
~ _ccn_cmp : 100 -> 108
- sub_1d38b7760
+ sub_1d53727c0
~ _ccnistkdf_ctr_cmac_internal : 388 -> 448
~ _ccmlkem_poly_decode_decompress_d1_masked : 128 -> 132
+ _cced25519_make_key_pair
- _ccpad_pkcs7_ecb_decrypt
~ _ccsigma_session_clear : 84 -> 72
- _ccpad_pkcs7_decrypt
~ _ccaes_ecb_decrypt : 856 -> 860
~ _cced25519_make_pub_internal : 220 -> 244
~ _cced25519_make_pub_with_rng : 72 -> 104
- _cced25519_make_key_pair
~ _cche_galois_key_generate_ws : 884 -> 924
~ _cche_galois_key_save_ws : 236 -> 248
~ _cche_galois_key_load_ws : 684 -> 740
+ _ccpad_pkcs7_ecb_decrypt
+ _ccpad_pkcs7_decrypt
~ _cccmac_final_generate_internal : 316 -> 328
~ _cccmac_final_verify_internal : 112 -> 148
~ _cczp_generate_non_zero_element_ws : 268 -> 288
~ _ccec_x963_import_priv_ws : 280 -> 272
```
