# -*- coding: utf-8 -*-
# from odoo import http


# class GestionAchat(http.Controller):
#     @http.route('/gestion_achat/gestion_achat', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gestion_achat/gestion_achat/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gestion_achat.listing', {
#             'root': '/gestion_achat/gestion_achat',
#             'objects': http.request.env['gestion_achat.gestion_achat'].search([]),
#         })

#     @http.route('/gestion_achat/gestion_achat/objects/<model("gestion_achat.gestion_achat"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gestion_achat.object', {
#             'object': obj
#         })

