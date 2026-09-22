import React from 'react';
import { 
  DatabaseZap, 
  ArrowRight, 
  CheckCircle2, 
  XCircle, 
  RefreshCw, 
  FileSpreadsheet,
  AlertCircle,
  Sparkles,
  HelpCircle
} from 'lucide-react';
import { usePlatform } from '../../context/PlatformContext';

export interface EmptyStateProps {
  title?: string;
  description?: string;
  buttonText?: string;
  icon?: React.ElementType;
  onAction?: () => void;
  showRequiredAttributes?: boolean;
  showTechnicalStatus?: boolean;
  showRestoreBenchmark?: boolean;
}

export const REQUIRED_TELECOM_ATTRIBUTES = [
  { name: 'Customer ID', code: 'customerID', type: 'Identifier', desc: 'Unique telecom subscriber key' },
  { name: 'Tenure', code: 'tenure', type: 'Numerical', desc: 'Months subscribed with carrier' },
  { name: 'Contract', code: 'Contract', type: 'Categorical', desc: 'Month-to-month, One year, Two year' },
  { name: 'Monthly Charges', code: 'MonthlyCharges', type: 'Numerical', desc: 'Active recurring bill amount' },
  { name: 'Total Charges', code: 'TotalCharges', type: 'Numerical', desc: 'Cumulative billing spend' },
  { name: 'Internet Service', code: 'InternetService', type: 'Categorical', desc: 'DSL, Fiber optic, No' },
  { name: 'Payment Method', code: 'PaymentMethod', type: 'Categorical', desc: 'Electronic check, Credit card, etc.' },
  { name: 'Churn', code: 'Churn', type: 'Binary Target', desc: 'Ground truth or target outcome' },
];

export const EmptyState: React.FC<EmptyStateProps> = ({
  title = 'No Telecom Dataset Loaded',
  description = 'Upload a telecom customer dataset from the Telecom Data Center to generate churn explanations, SHAP feature importance, and business insights.',
  buttonText = 'Go to Telecom Data Center',
  icon: Icon = DatabaseZap,
  onAction,
  showRequiredAttributes = true,
  showTechnicalStatus = true,
  showRestoreBenchmark = true,
}) => {
  const { setActiveTab, resetToDefaultDataset } = usePlatform();

  const handlePrimaryClick = () => {
    if (onAction) {
      onAction();
    } else {
      setActiveTab('data-center');
    }
  };

  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-8 sm:p-12 text-center shadow-xs flex flex-col items-center justify-center my-4 max-w-4xl mx-auto">
      {/* Icon */}
      <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-rose-50 text-rose-600 mb-4 shadow-xs">
        <Icon className="h-8 w-8" />
      </div>

      {/* Main Title & Subtitle */}
      <h3 className="text-xl font-bold tracking-tight text-slate-900 mb-2">
        {title}
      </h3>
      <p className="text-sm text-slate-500 max-w-xl mb-6 leading-relaxed">
        {description}
      </p>

      {/* Technical Guardrails Checklist */}
      {showTechnicalStatus && (
        <div className="w-full max-w-xl mb-6 rounded-xl bg-slate-50 border border-slate-200/80 p-3.5 text-xs text-left">
          <div className="flex items-center justify-between text-[11px] font-bold uppercase tracking-wider text-slate-500 mb-2.5">
            <span>Diagnostic Pre-Condition Checks</span>
            <span className="font-mono text-rose-600 font-semibold">Execution Halted (Safe State)</span>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-[11px]">
            <div className="flex items-center gap-1.5 text-rose-700 bg-rose-50/80 border border-rose-200/60 rounded-lg px-2 py-1">
              <XCircle className="h-3.5 w-3.5 flex-shrink-0 text-rose-600" />
              <span className="font-medium truncate">Dataset: Empty</span>
            </div>
            <div className="flex items-center gap-1.5 text-rose-700 bg-rose-50/80 border border-rose-200/60 rounded-lg px-2 py-1">
              <XCircle className="h-3.5 w-3.5 flex-shrink-0 text-rose-600" />
              <span className="font-medium truncate">Model: None</span>
            </div>
            <div className="flex items-center gap-1.5 text-rose-700 bg-rose-50/80 border border-rose-200/60 rounded-lg px-2 py-1">
              <XCircle className="h-3.5 w-3.5 flex-shrink-0 text-rose-600" />
              <span className="font-medium truncate">SHAP: None</span>
            </div>
            <div className="flex items-center gap-1.5 text-rose-700 bg-rose-50/80 border border-rose-200/60 rounded-lg px-2 py-1">
              <XCircle className="h-3.5 w-3.5 flex-shrink-0 text-rose-600" />
              <span className="font-medium truncate">Predictions: 0</span>
            </div>
          </div>
        </div>
      )}

      {/* Required Telecom Attributes Box */}
      {showRequiredAttributes && (
        <div className="w-full max-w-2xl mb-8 text-left rounded-2xl border border-slate-200/90 bg-slate-50/60 p-5">
          <div className="flex items-center justify-between mb-3">
            <h4 className="text-xs font-bold uppercase tracking-wider text-slate-700">
              Required Telecom Attributes Include:
            </h4>
            <span className="text-[11px] text-slate-400 font-medium">
              8 Standard Telecom Schema Columns
            </span>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
            {REQUIRED_TELECOM_ATTRIBUTES.map((attr) => (
              <div 
                key={attr.name}
                className="flex items-start justify-between rounded-xl bg-white border border-slate-200/80 p-2.5 shadow-2xs"
              >
                <div>
                  <div className="text-xs font-bold text-slate-900">{attr.name}</div>
                  <div className="text-[11px] text-slate-500 mt-0.5">{attr.desc}</div>
                </div>
                <span className="text-[10px] font-mono font-semibold px-2 py-0.5 rounded bg-slate-100 text-slate-600">
                  {attr.type}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Action Buttons */}
      <div className="flex flex-col sm:flex-row items-center gap-3">
        <button
          onClick={handlePrimaryClick}
          className="w-full sm:w-auto inline-flex items-center justify-center gap-2 rounded-xl bg-rose-600 px-6 py-2.5 text-xs font-bold text-white shadow-sm hover:bg-rose-700 transition-colors cursor-pointer"
        >
          <span>{buttonText}</span>
          <ArrowRight className="h-4 w-4" />
        </button>

        {showRestoreBenchmark && (
          <button
            onClick={() => {
              resetToDefaultDataset();
            }}
            className="w-full sm:w-auto inline-flex items-center justify-center gap-2 rounded-xl border border-slate-300 bg-white px-5 py-2.5 text-xs font-bold text-slate-700 shadow-2xs hover:bg-slate-50 transition-colors cursor-pointer"
          >
            <RefreshCw className="h-3.5 w-3.5 text-slate-500" />
            <span>Load Demo Benchmark Dataset</span>
          </button>
        )}
      </div>
    </div>
  );
};
