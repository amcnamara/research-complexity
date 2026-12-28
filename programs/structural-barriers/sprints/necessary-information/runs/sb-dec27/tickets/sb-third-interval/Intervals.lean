import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Integer geometry and limiting charge comparisons for the two groups
of strips in proof.md. The search law, finite-field counting and convergence
of the normalized charges are separate arguments in the proof. -/

namespace ThirdInterval
open Finset Real
noncomputable section

/-- A special first and third offset determine a special second offset.
The radii are floor values, so the second radius is at least their sum. -/
theorem special_second (m u w r₁ r₂ r₃ : ℤ)
    (width : r₁ + r₃ ≤ r₂) (first : |u - m| ≤ r₁) (third : |w + 2*m| ≤ r₃) :
    |(-u-w) - m| ≤ r₂ := by
  rw [abs_le] at first third ⊢
  omega

def ordinary (D w : ℤ) : Prop := 100*|w| ≤ 13*D
def special (D w : ℤ) : Prop := 1000*|3*w-D| ≤ 3*D

/-- Use the representative near D/3 for each special offset.
By symmetry this handles all mixed triples. -/
theorem no_mixed (D u v w : ℤ) (pos : 0 < D)
    (hu : special D u) (hv : ordinary D v) (hw : ordinary D w ∨ special D w) :
    ¬ D ∣ u + v + w := by
  unfold special at hu
  unfold ordinary at hv
  unfold ordinary special at hw
  have bounds : 0 < u + v + w ∧ u + v + w < D := by
    have ab (i : ℤ) : -|i| ≤ i ∧ i ≤ |i| := abs_le.mp le_rfl
    have au := ab (3*u-D)
    have av := ab v
    rcases hw with h | h
    · have aw := ab w
      omega
    · have aw := ab (3*w-D)
      omega
  intro hd
  have h := Int.emod_eq_zero_of_dvd hd
  rw [Int.emod_eq_of_lt bounds.1.le bounds.2] at h
  exact bounds.1.ne' h

/-- A nontriple row covered by one strip of each kind. Only the two
permissions and the residual are needed by its vertical. -/
theorem mixed_pair {I : Type*} (y : I) (C P Q R A₀ Aₛ Aₒ : Set I)
    (small : A₀ ⊆ Aₛ) (large : Aₛ ⊆ Aₒ)
    (ha : y ∈ A₀) (hp : y ∈ P) (hq : y ∈ Q) (hr : y ∈ R) :
    y ∈ P ∩ Aₒ ∧ y ∈ C ∪ (Q ∩ Aₛ) ∧ y ∈ P ∩ Q ∩ R :=
  ⟨⟨hp,large (small ha)⟩, Or.inr ⟨hq,small ha⟩, ⟨hp,hq⟩,hr⟩

def L₀ : ℝ := 3000/3499
def L (t : ℝ) := L₀ + t/2
def x (t : ℝ) := 1001/2501 + t
def a (t : ℝ) := 502/3003 + 3*t
def b (t : ℝ) := 499/3000 - t
def c (t : ℝ) := 2501/1001000 - t
def J : ℝ := log (4/3) / log 2
def K : ℝ := log (81/56) / (2*log 2)
def α : ℝ := 1/10000

theorem parameters (ε : ℝ) (he : 0 < ε) :
    0 < α * min α (ε/4) / 100 ∧ α * min α (ε/4) / 100 ≤ 1/10^10 := by
  have h : 0 < min α (ε/4) := lt_min (by norm_num [α]) (by linarith)
  have h' := min_le_left α (ε/4)
  unfold α at *
  constructor <;> linarith

theorem margins (t : ℝ) (ht : 0 < t) :
    x t * (1-a t) < 1/3 ∧ (1-x t)*(1-b t)*2/3 < 1/3 ∧ x t*c t < 1/1000 := by
  unfold x a b c
  refine ⟨?_,?_,?_⟩ <;> linarith only [ht,sq_nonneg t]

theorem geometry (t : ℝ) (ht : 0 < t) (cap : t ≤ 1/10^10) :
    3*(58/1000)*(1-58/1000) < a t - c t ∧
    a t - c t < 3*(61/1000)*(1-61/1000) ∧
    0 < c t - 100*t ∧ c t < 1/400 ∧
    (1:ℝ)/400 < 3*(58/1000-2*α)^2/4 := by
  unfold a c α
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem improvement (t : ℝ) (ht : 0 < t) :
    (2:ℝ)^(-L t) < (2:ℝ)^(-L₀) := by
  apply Real.rpow_lt_rpow_of_exponent_lt (by norm_num)
  unfold L
  linarith

/-- Power comparisons for the two logarithm charges, as in the
full disclosure proof. -/
theorem prices : J < 5/12 ∧ K < 4/15 := by
  have pos : 0 < log 2 := Real.log_pos (by norm_num)
  have hj := log_lt_log (by norm_num : (0:ℝ) < (4/3)^12)
    (by norm_num : ((4:ℝ)/3)^12 < 2^5)
  have hk := log_lt_log (by norm_num : (0:ℝ) < (81/56)^15)
    (by norm_num : ((81:ℝ)/56)^15 < 2^8)
  rw [log_pow,log_pow] at hj hk
  norm_num at hj hk
  unfold J K
  rw [div_lt_iff₀ pos, div_lt_iff₀ (show 0 < 2*log 2 by linarith)]
  constructor <;> linarith only [hj,hk]

theorem block_length (ε η : ℝ) (he : 0 < η) (hw : η ≤ ε/4) :
    K * (α*η) + 3*η < ε := by
  have h := mul_lt_mul_of_pos_right prices.2 he
  unfold α
  linarith

theorem budgets (t : ℝ) (ht : 0 < t) :
    (1+a t-c t/3)*L t - (5*L t/3-K-5*J/2)*(100*t) < 1 ∧
    (1+b t)*L t < 1 := by
  have A := mul_lt_mul_of_pos_right prices.1 ht
  have B := mul_lt_mul_of_pos_right prices.2 ht
  unfold L L₀ a b c
  constructor <;> linarith only [ht,A,B,sq_nonneg t]


/-- Sum in actual row units, before adding the search and rounding allowances.
O, S are the selected strips of each type, T the verticals covered once or
twice, and Z the layers. The finite incidence equalities are premises.
H, A, N, M count all, served, ordinary triple and special triple rows.
ko and ks count incident strips at each short served vertical. -/
theorem charges {O S T Z : Type*} [Fintype O] [Fintype S] [Fintype T] [Fintype Z]
    (D H A N M u : ℝ) (ms : S → ℝ) (nz mz : Z → ℝ) (ko ks : T → ℝ)
    (ord : ∑ _i : O, D^2 = D*(∑ v, ko v) + 3*N)
    (spec : ∑ _i : S, D^2 = D*(∑ v, ks v) + 3*M)
    (full : ∑ i, ms i = 3*M)
    (layers : ∑ z, (D^2-mz z-nz z) = H-N-M)
    (ordinaryRows : ∑ z, nz z = N) (specialRows : ∑ z, mz z = M)
    (short : ∑ _v : T, D = A-N-M) :
    K*M + (∑ _i : O, D^2*(u/3)) + (∑ i, (D^2-ms i/2)*J) +
      (∑ z, ((D^2-mz z-nz z)*u + mz z*J + nz z*(2*u/3))) +
      (∑ v, D*(u-ko v*(u/3)-ks v*J)) =
    (H+A-(N+M)/3)*u - (5*u/3-K-5*J/2)*M := by
  have o : ∑ _i : O, D^2*(u/3) = (D*(∑ v, ko v) + 3*N)*(u/3) := by
    rw [← sum_mul,ord]
  have s : ∑ i, (D^2-ms i/2)*J = (D*(∑ v, ks v) + 3*M/2)*J := by
    rw [← sum_mul,sum_sub_distrib,spec]
    have half : ∑ i, ms i/2 = (∑ i, ms i)/2 := by
      simp_rw [div_eq_mul_inv,sum_mul]
    rw [half,full]
    ring
  have z : ∑ z, ((D^2-mz z-nz z)*u + mz z*J + nz z*(2*u/3)) =
      (H-N-M)*u + M*J + N*(2*u/3) := by
    rw [sum_add_distrib,sum_add_distrib,← sum_mul,← sum_mul,← sum_mul,
      layers,specialRows,ordinaryRows]
  have v : ∑ v, D*(u-ko v*(u/3)-ks v*J) =
      (A-N-M)*u - D*(∑ v, ko v)*(u/3) - D*(∑ v, ks v)*J := by
    rw [← short,sum_mul,mul_sum,sum_mul,mul_sum,sum_mul,
      ← sum_sub_distrib,← sum_sub_distrib]
    exact sum_congr rfl fun _ _ => by ring
  rw [o,s,z,v]
  ring

#print axioms special_second
#print axioms no_mixed
#print axioms mixed_pair
#print axioms parameters
#print axioms margins
#print axioms geometry
#print axioms improvement
#print axioms prices
#print axioms block_length
#print axioms budgets
#print axioms charges
end
end ThirdInterval
