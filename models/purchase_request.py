# -*- coding: utf-8 -*-*

from odoo import models, fields, api

class PurchaseRequest(models.Model):
    _name = 'purchase.request'
    _inherit = 'mail.thread'
    _description = 'Demande achat des employer'

    name = fields.Char(string='reference' ,required=True ,copy=False,readonly=True,default=lambda self:('New'))
    requester_id = fields.Many2one('res.users',string='Demandeur',default = lambda self:self.env.user ,tracking = True)
    date_requested = fields.Datetime(string='Date demander',default = fields.Datetime.now)
    state = fields.Selection([
        ('draft','brouillon'),
        ('submit','soumise'),
        ('approved','approvée'),
        ('refused','refusée'),
        

    ],string='Status',default ='draft',tracking =True)
    lines_ids = fields.One2many('purchase.request.line','request_id',string='ligne de demande')



class PurchaseRequestLine(models.Model):
    _name = 'purchase.request.line'
    _description = 'line de damande dachat'

    request_id = fields.Many2one('purchase.request',string='Demande') 
    product_id = fields.Many2one('product.product',string='Produit',required=True)
    description = fields.Char(string='Description')
    quantity = fields.Float(string='quantite')
    
    
    
    
    
    


