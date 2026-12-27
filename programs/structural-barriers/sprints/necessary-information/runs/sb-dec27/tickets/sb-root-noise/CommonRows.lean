import Peeling
import Excursions

/-! Derive (4) in returns.md from (3) for arbitrary overlapping events.
The same D works simultaneously over all pairs of forecast sequences.
Here p is the joint subprobability on good edges. All denominators μ, ν
are still the original marginal weights. -/
namespace CommonRows
open Finset Peeling Surviving Excursions
noncomputable section
variable {U V I : Type*} [Fintype U] [Fintype V] [Fintype I]
    [DecidableEq U] [DecidableEq V]

def out (J : Finset (U × V)) (u : U) : Finset V :=
  univ.filter fun v => (u,v) ∈ J

def back (J : Finset (U × V)) (A : Finset U) (v : V) : Finset U :=
  A.filter fun u => (u,v) ∈ J

def col (A : Finset U) (v : V) : Finset (U × V) :=
  univ.filter fun e => e.1 ∈ A ∧ e.2 = v

theorem out_mass (J : Finset (U × V)) (p : U → V → ℝ) (u : U) :
    ∑ v ∈ out J u, p u v = ∑ e ∈ J ∩ row Prod.fst u, p e.1 e.2 := by
  refine sum_bij (fun v _ => (u,v)) ?_ ?_ ?_ ?_
  · intro v hv
    simp [out] at hv
    simp [row, hv]
  · intro v _ v' _ eq
    exact congrArg Prod.snd eq
  · rintro ⟨w,v⟩ hv
    simp [row] at hv
    rcases hv with ⟨mem,rfl⟩
    exact ⟨v, by simp [out, mem], rfl⟩
  · intros
    rfl

theorem back_mass (J : Finset (U × V)) (p : U → V → ℝ) (A : Finset U) (v : V) :
    ∑ u ∈ back J A v, p u v = ∑ e ∈ J ∩ col A v, p e.1 e.2 := by
  refine sum_bij (fun u _ => (u,v)) ?_ ?_ ?_ ?_
  · intro u hu
    simp [back] at hu
    simp [col, hu]
  · intro u _ u' _ eq
    exact congrArg Prod.fst eq
  · rintro ⟨u,w⟩ hw
    simp [col] at hw
    rcases hw with ⟨mem,hu,rfl⟩
    exact ⟨u, by simp [back, mem, hu], rfl⟩
  · intros
    rfl

theorem common (p : U → V → ℝ) (μ : U → ℝ) (ν : V → ℝ) (A : I → Finset U)
    (b θ : ℝ) (hθ : 0 < θ)
    (hp : ∀ u v, 0 ≤ p u v) (hμ : ∀ u, 0 < μ u) (hν : ∀ v, 0 < ν v)
    (μ1 : ∑ u, μ u = 1) (ν1 : ∑ v, ν v = 1)
    (cap : ∀ u, ∑ v, p u v ≤ μ u)
    (good : 1-b ≤ ∑ u, ∑ v, p u v) :
    ∃ D : Finset U, (∑ u ∈ Dᶜ, μ u) ≤ 2 * (b + Fintype.card I * (4*θ)) ∧
      ∀ a u, u ∈ D ∩ A a →
      ∀ (f : Bool → ℕ → U → ℝ) (g : Bool → ℕ → V → ℝ) (τ : ℝ) (K : ℕ),
      (∀ i k, k < K → ∀ x, tail (p x) (f i (k+1) x) (g i k) τ ≤ μ x / 8) →
      (∀ i k, k < K → ∀ v, tail (fun w => p w v) (g i k v) (f i k) τ ≤ θ * ν v) →
      ∀ k, k ≤ K → ∃ w ∈ D ∩ A a, ∀ i, |f i k u - f i 0 w| ≤ 2 * (k : ℝ) * τ := by
  let B : I × V → Finset (U × V) := fun z => col (A z.1) z.2
  let c : I × V → ℝ := fun z => 4 * θ * ν z.2
  have sumc : ∑ z, c z = Fintype.card I * (4*θ) := by
    rw [Fintype.sum_prod_type]
    simp [c, ← mul_sum, ν1]
  have pos : ∀ z, 0 ≤ c z := fun z =>
    (mul_pos (mul_pos (by norm_num) hθ) (hν z.2)).le
  have rows : ∀ u, ∑ e ∈ (univ : Finset (U × V)) ∩ row Prod.fst u, p e.1 e.2 ≤ μ u := by
    intro u
    rw [← out_mass]
    simpa [out] using cap u
  obtain ⟨J, _, first, second, bound⟩ := retain (fun e : U × V => p e.1 e.2)
    Prod.fst μ univ B c b (fun e => hp e.1 e.2) (fun x => (hμ x).le) μ1
    rows pos (by rw [Fintype.sum_prod_type]; exact good)
  let D := univ.filter fun u => ¬Disjoint J (row Prod.fst u)
  have dm : ∀ u, u ∈ D ↔ ¬Disjoint J (row Prod.fst u) := by
    simp [D]
  refine ⟨D, ?_, ?_⟩
  · rw [sumc] at bound
    have compl : Dᶜ = univ.filter fun u => Disjoint J (row Prod.fst u) := by
      ext
      simp [dm]
    rw [compl, sum_filter]
    exact bound
  intro a u hu f g τ K hcoarse hfine k hk
  have enter : ∀ x v, (x,v) ∈ J → x ∈ D := by
    intro x v mem
    rw [dm]
    exact not_disjoint_iff.mpr ⟨(x,v), mem, by simp [row]⟩
  refine excursion p hp (D ∩ A a) (out J) (back J (A a)) ?_
    (fun x => μ x / 8) (fun v => θ * ν v) ?_ ?_ f g τ K
    (fun i j hj x _ => hcoarse i j hj x) hfine k hk u hu
  · intro v w hw
    have t := mem_filter.mp hw
    exact mem_inter.mpr ⟨enter w v t.2, t.1⟩
  · intro x hx
    rw [out_mass]
    have rowbd := first x ((dm x).mp (mem_inter.mp hx).1)
    linarith only [hμ x, rowbd]
  · intro x hx v hv
    rw [back_mass]
    have colbd := second (a,v) (not_disjoint_iff.mpr
      ⟨(x,v), (mem_filter.mp hv).2, by simp [B, col, (mem_inter.mp hx).2]⟩)
    change 4 * θ * ν v ≤ ∑ e ∈ J ∩ col (A a) v, p e.1 e.2 at colbd
    rw [mul_assoc] at colbd
    have twice (q : ℝ) (hq : 0 < q) : q + q < 4 * q := by linarith only [hq]
    exact (twice _ (mul_pos hθ (hν v))).trans_le colbd

#print axioms common
end
end CommonRows
