from django.views.generic import TemplateView, FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.utils.translation import gettext as _
from django.utils import translation

from .models import Servico, Funcionario
from .forms import ContatoForm

class IndexView(TemplateView):
#class IndexView(FormView):
    template_name = 'index.html'
    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)

        #Rotina da traducao da view
        lang = translation.get_language()

        # Dados serao exibidos na ordem do id, se não desejar que exiba na ordem do id, é só remover .order_by('id')
        # Se desejar campos aleatórios, é digitar context['servicos'] = Servico.objects.order_by('?').all()
        context['servicos'] = Servico.objects.all().order_by('id')
        context['funcionarios'] = Funcionario.objects.all().order_by('id')
        # Rotina da traducao da view
        context['lang'] = lang
        translation.activate(lang)

        return context

    def form_valid(self, form, *args, **kwargs):
        form.send_mail()
        messages.success(self.request, _('E-mail enviado com sucesso'))
        return super(IndexView, self).form_valid(form, *args, **kwargs)

    def form_invalid(self, form, *args, **kwargs):
        messages.error(self.request, _('Erro ao enviar e-mail'))
        return super(IndexView, self).form_invalid(form, *args, **kwargs)

    """ Este funciona com função
    context = {
        'servicos': Servico.objects.all()
        'funcionarios': Funcionario.objects.all()
    }
    """


