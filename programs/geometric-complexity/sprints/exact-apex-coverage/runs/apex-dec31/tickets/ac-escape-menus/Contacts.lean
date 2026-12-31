import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The common-segment step for both changes of hull in redesign.md.
The scores may be restrictions of linear prices to any point set. -/
namespace ApexContacts

variable {E : Type*}

def face (M : Set E) (f : E → ℝ) : Set E :=
  {p | p ∈ M ∧ ∀ q ∈ M, f q ≤ f p}

theorem exchange {M : Set E} {f g : E → ℝ} {p q : E}
    (hp : p ∈ face M f) (hq : q ∈ face M g)
    {μ a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    (pf : f p - f q = μ*a) (pg : g p - g q = μ*b) :
    μ = 0 ∧ f p = f q ∧ g p = g q := by
  have first : f q ≤ f p := hp.2 q hq.1
  have second : g p ≤ g q := hq.2 p hp.1
  have hz : μ = 0 := by
    rcases lt_trichotomy μ 0 with h | h | h
    · linarith [mul_neg_of_neg_of_pos h ha]
    · exact h
    · linarith [mul_pos h hb]
  rw [hz, zero_mul] at pf pg
  exact ⟨hz, sub_eq_zero.mp pf, sub_eq_zero.mp pg⟩

/-- On the generic wall, all differences in either exposed segment are
annihilated by the other price. The two cross-constancy premises state this. -/
theorem common {M : Set E} {f g : E → ℝ} {p q : E}
    (hp : p ∈ face M f) (hq : q ∈ face M g)
    {μ a b : ℝ} (ha : 0 < a) (hb : 0 < b)
    (pf : f p - f q = μ*a) (pg : g p - g q = μ*b)
    (fg : ∀ z ∈ face M f, g z = g p)
    (gf : ∀ z ∈ face M g, f z = f q) :
    face M f = face M g := by
  obtain ⟨_, ef, eg⟩ := exchange hp hq ha hb pf pg
  apply Set.ext
  intro z
  constructor
  · intro hz
    refine ⟨hz.1, fun w hw => ?_⟩
    rw [fg z hz, eg]
    exact hq.2 w hw
  · intro hz
    refine ⟨hz.1, fun w hw => ?_⟩
    rw [gf z hz, ← ef]
    exact hp.2 w hw

def mix (t : ℝ) (f g : E → ℝ) : E → ℝ := fun p => (1-t)*f p + t*g p

theorem between {M : Set E} {f g : E → ℝ} {p : E}
    (hp : p ∈ face M f) (eq : face M f = face M g)
    {t : ℝ} (ht : 0 < t) (ht' : t < 1) :
    face M (mix t f g) = face M f := by
  have hpg : p ∈ face M g := eq ▸ hp
  have h1 : 0 < 1-t := by linarith
  apply Set.ext
  intro z
  constructor
  · intro hz
    have hm : (1-t)*f p + t*g p ≤ (1-t)*f z + t*g z := hz.2 p hp.1
    have hf : f p ≤ f z := by
      by_contra! h
      exact not_lt_of_ge hm (add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_left h h1)
        (mul_le_mul_of_nonneg_left (hpg.2 z hz.1) ht.le))
    exact ⟨hz.1, fun w hw => (hp.2 w hw).trans hf⟩
  · intro hz
    have hzg : z ∈ face M g := eq ▸ hz
    exact ⟨hz.1, fun w hw => add_le_add
      (mul_le_mul_of_nonneg_left (hz.2 w hw) h1.le)
      (mul_le_mul_of_nonneg_left (hzg.2 w hw) ht.le)⟩

/-- A child attaining the hull support has exactly its intersection with
the exposed face as its own exposed face. -/
theorem child {M A : Set E} (f : E → ℝ) (sub : A ⊆ M)
    (hit : ∃ p ∈ A, p ∈ face M f) : face A f = A ∩ face M f := by
  obtain ⟨p, hp, hm⟩ := hit
  apply Set.ext
  intro z
  exact ⟨fun hz => ⟨hz.1, sub hz.1, fun w hw => (hm.2 w hw).trans (hz.2 p hp)⟩,
    fun hz => ⟨hz.1, fun w hw => hz.2.2 w (sub hw)⟩⟩

#print axioms exchange
#print axioms common
#print axioms between
#print axioms child

end ApexContacts
