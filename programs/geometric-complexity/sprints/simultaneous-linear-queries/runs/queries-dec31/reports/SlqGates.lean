import SlqNative
import Mathlib.LinearAlgebra.Basis.VectorSpace

/- An acyclic scalar program keeps the entire old input when it appends
   one maximum. Each later wire can use every earlier scalar repeatedly.
   All affine-only parts between successive maxima are composed. -/
namespace SlqGates
open Filter
noncomputable section

inductive Graph : (E : Type) → [AddCommGroup E] → [Module ℝ E] → ℕ → (E → ℝ) → Prop where
  | last {E : Type} [AddCommGroup E] [Module ℝ E] (l : E →ₗ[ℝ] ℝ) (b : ℝ) :
      Graph E 0 (fun x => l x + b)
  | gate {E : Type} [AddCommGroup E] [Module ℝ E] {n : ℕ} {f : E × ℝ → ℝ}
      (l r : E →ₗ[ℝ] ℝ) (b c : ℝ) (tail : Graph (E × ℝ) n f) :
      Graph E (n+1) (fun x => f (x, max (l x + b) (r x + c)))

inductive Hinges : (E : Type) → [AddCommGroup E] → [Module ℝ E] → ℕ → (E → ℝ) → Prop where
  | last {E : Type} [AddCommGroup E] [Module ℝ E] (l : E →ₗ[ℝ] ℝ) :
      Hinges E 0 l
  | gate {E : Type} [AddCommGroup E] [Module ℝ E] {n : ℕ} {f : E × ℝ → ℝ}
      (g : E →ₗ[ℝ] ℝ) (tail : Hinges (E × ℝ) n f) :
      Hinges E (n+1) (fun x => f (x, max (g x) 0))

variable {E U : Type} [AddCommGroup E] [Module ℝ E] [AddCommGroup U] [Module ℝ U]
  {n : ℕ} {f : E → ℝ}

theorem Hinges.pre (p : Hinges E n f) (L : U →ₗ[ℝ] E) :
    Hinges U n (fun x => f (L x)) := by
  induction p generalizing U with
  | last l => exact .last (l.comp L)
  | gate g _ ih =>
    exact .gate (g.comp L) (ih (L.prodMap (LinearMap.id : ℝ →ₗ[ℝ] ℝ)))

theorem Hinges.binary (l r : E →ₗ[ℝ] ℝ) {F : E × ℝ → ℝ}
    (p : Hinges (E × ℝ) n F) :
    Hinges E (n+1) (fun x => F (x, max (l x) (r x))) := by
  let t := LinearMap.fst ℝ E ℝ
  let R := t.prod (r.comp t + LinearMap.snd ℝ E ℝ)
  have eq (x : E) : R (x, max ((l - r) x) 0) = (x, max (l x) (r x)) := by
    change (x, r x + max (l x - r x) 0) = _
    rw [add_max, add_zero, add_sub_cancel]
  simp_rw [← eq]
  exact .gate (l-r) (p.pre R)

/-- Inequalities between unequal leading slopes eventually decide a gate,
    irrespective of intercepts. -/
theorem dominates {a b : ℝ} (h : a < b) (c d : ℝ) :
    ∀ᶠ t : ℝ in atTop, t*a+c < t*b+d := by
  filter_upwards [eventually_gt_atTop ((c-d)/(b-a))] with t ht
  have := (div_lt_iff₀ (sub_pos.mpr h)).mp ht
  linarith

theorem compare (a b c d : ℝ) :
    ∃ z : ℝ, ∀ᶠ t : ℝ in atTop, max (t*a+c) (t*b+d) = t * max a b + z := by
  rcases lt_trichotomy a b with h|rfl|h
  · refine ⟨d, ?_⟩
    filter_upwards [dominates h c d] with t ht
    rw [max_eq_right ht.le, max_eq_right h.le]
  · exact ⟨max c d, Eventually.of_forall fun t => by rw [max_self, add_max]⟩
  · refine ⟨c, ?_⟩
    filter_upwards [dominates h d c] with t ht
    rw [max_eq_left ht.le, max_eq_left h.le]

/-- One fixed homogeneous program gives the eventual slope on every ray.
    Both the threshold and the intercept may depend on the ray and offset. -/
theorem Graph.slope (p : Graph E n f) :
    ∃ F, Hinges E n F ∧ ∀ x y : E, ∃ c : ℝ,
      ∀ᶠ t : ℝ in atTop, f (t • x + y) = t * F x + c := by
  induction p with
  | last l b =>
    exact ⟨l,.last l,fun x y => ⟨l y+b, Eventually.of_forall fun t => by
      simp [add_assoc]⟩⟩
  | gate l r b c _ ih =>
    obtain ⟨F,hF,ray⟩ := ih
    refine ⟨_,Hinges.binary l r hF,fun x y => ?_⟩
    obtain ⟨z,hz⟩ := compare (l x) (r x) (l y+b) (r y+c)
    obtain ⟨k,hk⟩ := ray (x, max (l x) (r x)) (y,z)
    refine ⟨k,?_⟩
    filter_upwards [hz,hk] with t ht h
    simp only [map_add, map_smul, smul_eq_mul, add_assoc, ht]
    exact h

/-- Eventual affine evaluation on rays with a common base price. -/
def Tangent (f : E → ℝ) (x : E) (D : E → ℝ) :=
  ∀ v, ∀ᶠ t : ℝ in atTop, f (t • x + v) = t * f x + D v

def bend (a b : ℝ) := if 0 < a then b else if a < 0 then 0 else max b 0

theorem hingeRay (a b : ℝ) :
    ∀ᶠ t : ℝ in atTop, max (t*a+b) 0 = t * max a 0 + bend a b := by
  rcases lt_trichotomy a 0 with h|rfl|h
  · filter_upwards [dominates h b 0] with t ht
    simp only [mul_zero, add_zero] at ht
    simp [max_eq_right ht.le, max_eq_right h.le, bend, h, not_lt.mpr h.le]
  · simp [bend]
  · filter_upwards [dominates h 0 b] with t ht
    simp only [mul_zero, add_zero] at ht
    simp [max_eq_left ht.le, max_eq_left h.le, bend, h]

theorem append {F D : E × ℝ → ℝ} (g : E →ₗ[ℝ] ℝ) (x : E)
    (ray : Tangent F (x,max (g x) 0) D) :
    Tangent (fun y => F (y,max (g y) 0)) x (fun v => D (v,bend (g x) (g v))) := by
  intro v
  filter_upwards [ray (v,bend (g x) (g v)), hingeRay (g x) (g v)] with t ht he
  simp only [map_add, map_smul, smul_eq_mul, he]
  exact ht

theorem strict {D : E × ℝ → ℝ} (p : Hinges (E × ℝ) n D) (g : E →ₗ[ℝ] ℝ)
    (x : E) (h : g x ≠ 0) : Hinges E n (fun v => D (v,bend (g x) (g v))) := by
  rcases lt_or_gt_of_ne h with hn|hp
  · simp only [bend, if_neg (not_lt.mpr hn.le), if_pos hn]
    exact p.pre (LinearMap.inl ℝ E ℝ)
  · simp only [bend, if_pos hp]
    exact p.pre (LinearMap.id.prod g)

theorem tied {D : E × ℝ → ℝ} (p : Hinges (E × ℝ) n D) (g : E →ₗ[ℝ] ℝ)
    (x : E) (h : g x = 0) : Hinges E (n+1) (fun v => D (v,bend (g x) (g v))) := by
  simp only [h, bend, lt_self_iff_false, if_false]
  exact .gate g p

#print axioms Hinges.pre
#print axioms Hinges.binary
#print axioms Graph.slope
#print axioms append
#print axioms strict
#print axioms tied
end
end SlqGates
