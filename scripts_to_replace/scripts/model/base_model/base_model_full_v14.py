from scripts.src.core.common.config import ModelKeyword

# Model includes all detailed reactions
glycolysis_reaction_list = [
    {
        'id': 'HEX_c',
        'sub': [('GLC_c', 'abcdef')],
        'pro': [('DHAP_c', 'cba'), ('GAP_c', 'def')],
    },
    {
        'id': 'TPI_c',
        'sub': [('DHAP_c', 'abc')],
        'pro': [('GAP_c', 'abc')],
        'reverse': True
    },
    {
        'id': 'G3PDH_c',
        'sub': [('DHAP_c', 'abc')],
        'pro': [('G3P_c', 'abc')],
        'reverse': True
    },
    {
        'id': 'PYK_c',
        'sub': [('GAP_c', 'abc')],
        'pro': [('PYR_c', 'abc')],
    },

    {
        'id': 'LDH_c',
        'sub': [('PYR_c', 'abc')],
        'pro': [('LAC_c', 'abc')],
        'reverse': True
    },
 #
]

tca_reaction_list = [
    {
        'id': 'PDH_m',
        'sub': [('PYR_m', 'abc')],
        'pro': [('ACCOA_m', 'bc'), ('CO2', 'a')],
    },
    {
        'id': 'CS_m',
        'sub': [('OAC_m', 'abcd'), ('ACCOA_m', 'ef')],
        'pro': [('CIT_m', 'dcbafe')],
    },
    {
        'id': 'ACONT_ICDH_m',
        'sub': [('CIT_m', 'abcdef')],
        'pro': [('AKG_m', 'abcef'), ('CO2', 'd')],
        'reverse': True
    },
    {
        'id': 'AKGD_SUCOAS_m',
        'sub': [('AKG_m', 'abcde')],
        'pro': [('SUC_m', 'bcde'), ('CO2', 'a')],
    },
    {
        'id': 'SUCD_m',
        'sub': [('SUC_m', 'abcd')],
        'pro': [('FUM_m', 'abcd')],
        'reverse': True
    },
    {
        'id': 'FUMH_m',
        'sub': [('FUM_m', 'abcd')],
        'pro': [('MAL_m', 'abcd')],
        'reverse': True
    },
    {
        'id': 'MDH_m',
        'sub': [('MAL_m', 'abcd')],
        'pro': [('OAC_m', 'abcd')],
        'reverse': True
    },
    {
        'id': 'PC_m',
        'sub': [('PYR_m', 'abc'), ('CO2', 'd')],
        'pro': [('OAC_m', 'abcd')],
    },
]

glu_reaction_list = [
    {
        'id': 'GLUD_m',
        'sub': [('AKG_m', 'abcde')],
        'pro': [('GLU_m', 'abcde')],
        'reverse': True
    },
    {
        'id': 'GLND_m',
        'sub': [('GLN_m', 'abcde')],
        'pro': [('GLU_m', 'abcde')],
    },
  #  {
  #      'id': 'GLNS_c',
  #      'sub': [('GLU_c', 'abcde')],
  #      'pro': [('GLN_c', 'abcde')],
  #  },
    {
        'id': 'ASPTA_m',
        'sub': [('ASP_m', 'abcd'), ('AKG_m', 'efghi')],
        'pro': [('OAC_m', 'abcd'), ('GLU_m', 'efghi')],
        'reverse': True
    },

]

ala_reaction_list = [
    {
        'id': 'ALA_input',
        'sub': [('ALA_e', 'abc')],
        'pro': [('ALA_c', 'abc')],
    },
    {
        'id': 'GPT_c',
        'sub': [('PYR_c', 'abc'), ('GLU_c', 'defgh')],
        'pro': [('ALA_c', 'abc'), ('AKG_c', 'defgh')],
        'reverse': True
    },
]


# All exchange reaction related to mitochondria will be put here.
exchange_reaction_list = [
    {
        'id': 'PYR_trans',
        'sub': [('PYR_c', 'abc')],
        'pro': [('PYR_m', 'abc')],
        'reverse': True, #v9
    },
    {
        'id': 'ASPGLU_m',
        'sub': [('ASP_m', 'abcd'), ('GLU_c', 'efghi')],
        'pro': [('ASP_c', 'abcd'), ('GLU_m', 'efghi')],
        'reverse': True
    },
    {
        'id': 'AKGMAL_m',
        'sub': [('MAL_c', 'abcd'), ('AKG_m', 'efghi')],
        'pro': [('MAL_m', 'abcd'), ('AKG_c', 'efghi')],
        'reverse': True
    },
    {
        'id': 'CIT_trans',
        'sub': [('MAL_m', 'abcd'), ('CIT_c', 'efghij')],
        'pro': [('MAL_c', 'abcd'), ('CIT_m', 'efghij')],
        'reverse': True
    },
    {
        'id': 'GLN_trans',
        'sub': [('GLN_c', 'abcde')],
        'pro': [('GLN_m', 'abcde')],
        'reverse': True
    },

    # If this flux is missed, the total flux network will be unbalanced. Guess it is because other transport pathway
    # of glutamate is not sufficient to transport large amount of glutamate from mitochondria to cytosol.
    {
        'id': 'GLU_trans',
        'sub': [('GLU_c', 'abcde')],
        'pro': [('GLU_m', 'abcde')],
        'reverse': True
    },
]

intake_secret_reaction_list = [
    {
        'id': 'GLC_input',
        'sub': [('GLC_e', 'abcdef')],
        'pro': [('GLC_c', 'abcdef')],
    },
    {
        'id': 'GLN_input',
        'sub': [('GLN_e', 'abcde')],
        'pro': [('GLN_c', 'abcde')],
    },
    {
        'id': 'ASP_input',
        'sub': [('ASP_e', 'abcd')],
        'pro': [('ASP_c', 'abcd')],
    },
    {
        'id': 'LAC_output',
        'sub': [('LAC_c', 'abc')],
        'pro': [('LAC_e', 'abc')],
    },
    ## added from infusion_model
    {
        'id': 'GLC_unlabelled_input',
        'sub': [('GLC_unlabelled_e', 'abcdef')],
        'pro': [('GLC_c', 'abcdef')],
    },
]


biomass_reaction_list = [
    {
        'id': 'BIOMASS_REACTION',
        'sub': [
            ('ALA_c', '', 0.5360230145753),
            ('ASP_c', '', 3.12819681162304),
            ('GLN_c', '', 0.862662039082123),
            ('GLU_c', '', 0.757970044047885),

            ],
        'pro': [('BIOMASS', '')],
    },
    {
        'id': 'G3P_sink',
        'sub': [('G3P_c', 'abc')],
        'pro': [('G3P_e', 'abc')],
    },
]

reaction_dict = {
    'glycolysis_reaction': glycolysis_reaction_list,
  #  'ser_gly_reaction': ser_gly_reaction_list,
    'tca_reaction': tca_reaction_list,
    'glu_reaction': glu_reaction_list,
 #   'ppp_reaction': ppp_reaction_list,
    'exchange_reaction': exchange_reaction_list,
    'intake_secret_reaction': intake_secret_reaction_list,
    'ala_reaction': ala_reaction_list,
    'biomass_reaction': biomass_reaction_list,
}

emu_excluded_metabolite_set = {
    'CO2', 'BIOMASS', 'GLC_e', 'GLN_e', 'ASP_e', 'ALA_e', 'LAC_e', 'ACCOA_lipid',
    '1CTHF_c', 'RIB5P_stock', 'G3P_e', #
    'GLC_unlabelled_e',  # Added 
    'G3P_e'
    }

symmetrical_metabolite_set = {'SUC_m', 'FUM_m'}

balance_excluded_metabolite_set = emu_excluded_metabolite_set

added_input_metabolite_set = {'GLC_e', 'GLN_e'}

model_compartment_set = {'m', 'c', 'e'}

composite_reaction_list = None


#composite_reaction_list = None
# Replaced for infusion model
if composite_reaction_list is None:
    composite_reaction_list = []

composite_reaction_list.extend([
    {
        'id': 'GLC_total_input',
        'comp': [('GLC_input', ), ('GLC_unlabelled_input', )],
        ModelKeyword.flux_range: ModelKeyword.add_range_type
    },
])

