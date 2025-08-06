# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class gestion_achat(models.Model):
#     _name = 'gestion_achat.gestion_achat'
#     _description = 'gestion_achat.gestion_achat'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

