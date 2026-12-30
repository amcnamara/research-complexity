import Strict
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Strict lower bounds at an offset tie and on one scalar join.
The only imported graph semantics are from full-reading/Strict.lean. -/

open StrictWork
namespace TieSurface
noncomputable section

variable {W X Y : Type} [AddCommGroup W] [Module ℝ W]
  [AddCommGroup X] [Module ℝ X] [AddCommGroup Y] [Module ℝ Y]

def Pyramid (f : X → ℝ) (p : X × ℝ) := max 0 (p.2 + f p.1)

def SurfaceBound (f : X → ℝ) (k : ℕ) : Prop :=
  ∀ (V : Type) [AddCommGroup V] [Module ℝ V] (J : X × ℝ →ₗ[ℝ] V)
    (ps : List (Step V)) (L : V →ₗ[ℝ] ℝ),
    (∀ p, L (run ps (J p)) = Pyramid f p) →
    ∃ x, k ≤ count ps (J (x, -f x))

def JoinValue (f : X → ℝ) (g : Y → ℝ) (p : X × (Y × ℝ)) :=
  max (f p.1) (p.2.2 + g p.2.1)

theorem unchanged (ps : List (Step W)) (x : W) (h : count ps x = 0) :
    freeze ps x = ps := by
  induction ps generalizing x with
  | nil => rfl
  | cons p ps ih =>
    have ha : strict (p.test x) = 0 ∧ count ps (p.run x) = 0 := by
      simpa [count] using h
    have hz : p.test x = 0 := by simpa [strict] using ha.1
    simp [freeze, Step.freeze, hz, ih _ ha.2]

theorem readout (ps : List (Step W)) (L : W →ₗ[ℝ] ℝ) (a b : W) (v : ℝ)
    (h : ∃ δ : ℝ, 0 < δ ∧ ∀ t : ℝ, 0 < t → t < δ →
      L (run ps (a + t • b)) = L (run ps a) + t*v) :
    L (run (freeze ps a) b) = v := by
  obtain ⟨δ, hd, ev⟩ := h
  obtain ⟨η, he, step⟩ := germ ps a b
  obtain ⟨t, ht, hm⟩ := exists_between (lt_min hd he)
  have r := ev t ht (lt_min_iff.mp hm).1
  rw [(step t ht (lt_min_iff.mp hm).2).1, map_add, map_smul, smul_eq_mul] at r
  exact mul_left_cancel₀ ht.ne' (add_left_cancel r)

theorem pyramid_bound {f : X → ℝ} {s : ℕ} (hf : Bound f s)
    (f0 : f 0 = 0) (hom : ∀ (t : ℝ) x, 0 < t → f (t • x) = t*f x) :
    Bound (fun z : X × ℝ => max (f z.1) z.2) (s+1) := by
  intro V _ _ J ps L correct
  let a := J (0, -1)
  let K := J.comp (LinearMap.inl ℝ X ℝ)
  have base : L (run ps a) = 0 := by simp [a, correct, f0]
  have first : 1 ≤ count ps a := by
    by_contra! h
    have same := unchanged ps a (by omega)
    have zero : L (run (freeze ps a) (J (0, 1))) = 0 := by
      apply readout
      refine ⟨1, one_pos, fun t _ ht => ?_⟩
      rw [base]
      unfold a
      rw [← J.map_smul, ← J.map_add, correct]
      simp [f0]
      linarith
    rw [same, correct] at zero
    simp [f0] at zero
  have second (x : X) : L (run (freeze ps a) (K x)) = f x := by
    apply readout
    refine ⟨1 / (|f x| + 1), by positivity, fun t ht hd => ?_⟩
    have hpos : 0 < |f x| + 1 := by positivity
    have ok : -1 ≤ t*f x := by
      have bound := (lt_div_iff₀ hpos).mp hd
      have lower := mul_le_mul_of_nonneg_left (neg_abs_le (f x)) ht.le
      linarith
    rw [base]
    change L (run ps (J (0, -1) + t • J (x, 0))) = _
    rw [← J.map_smul, ← J.map_add, correct]
    simp [hom t x ht, max_eq_left ok]
  obtain ⟨x, hx⟩ := hf V K (freeze ps a) L second
  obtain ⟨δ, hd, step⟩ := germ ps a (K x)
  obtain ⟨t, ht, hδ⟩ := exists_between hd
  refine ⟨(0, -1) + t • (x, 0), ?_⟩
  rw [J.map_add, J.map_smul]
  change s + 1 ≤ count ps (a + t • K x)
  rw [(step t ht hδ).2]
  omega

theorem join_bound {f : X → ℝ} {g : Y → ℝ} {s b : ℕ}
    (hf : Bound f s) (hg : SurfaceBound g b)
    (f0 : f 0 = 0) (hom : ∀ (t : ℝ) x, 0 < t → f (t • x) = t*f x) :
    Bound (JoinValue f g) (s + b + 1) := by
  intro V _ _ J ps L correct
  let B := J.comp (LinearMap.inr ℝ X (Y × ℝ))
  have left (y : Y × ℝ) : L (run ps (B y)) = Pyramid g y := by
    simpa [B, JoinValue, Pyramid, f0] using correct (0, y)
  obtain ⟨y, hy⟩ := hg V B ps L left
  let a := B (y, -g y)
  let E : X × ℝ →ₗ[ℝ] X × (Y × ℝ) :=
    (LinearMap.fst ℝ X ℝ).prod ((LinearMap.inr ℝ Y ℝ).comp (LinearMap.snd ℝ X ℝ))
  let K := J.comp E
  have second (z : X × ℝ) :
      L (run (freeze ps a) (K z)) = max (f z.1) z.2 := by
    apply readout
    refine ⟨1, one_pos, fun t ht _ => ?_⟩
    change L (run ps (J (0, y, -g y) + t • J (z.1, 0, z.2))) =
      L (run ps (J (0, y, -g y))) + _
    rw [← J.map_smul, ← J.map_add, correct, correct]
    have sum : -g y + t*z.2 + g y = t*z.2 := by ring
    simp [JoinValue, hom t z.1 ht, f0, sum, mul_max_of_nonneg _ _ ht.le]
  obtain ⟨z, hz⟩ := pyramid_bound hf f0 hom V K (freeze ps a) L second
  obtain ⟨δ, hd, step⟩ := germ ps a (K z)
  obtain ⟨t, ht, hδ⟩ := exists_between hd
  refine ⟨(0, y, -g y) + t • E z, ?_⟩
  rw [J.map_add, J.map_smul]
  change s + b + 1 ≤ count ps (a + t • K z)
  rw [(step t ht hδ).2]
  change b ≤ count ps a at hy
  omega

/-- The small step witnessing the strict charge stays exactly at the offset tie. -/
theorem product_bound {f : X → ℝ} {g : Y → ℝ} {s b : ℕ}
    (hf : SurfaceBound f s) (hg : SurfaceBound g b) (g0 : g 0 = 0)
    (hom : ∀ (t : ℝ) y, 0 < t → g (t • y) = t*g y) :
    SurfaceBound (fun z : X × Y => f z.1 + g z.2) (s + b) := by
  intro V _ _ J ps L correct
  let A : X × ℝ →ₗ[ℝ] (X × Y) × ℝ :=
    ((LinearMap.inl ℝ X Y).comp (LinearMap.fst ℝ X ℝ)).prod (LinearMap.snd ℝ X ℝ)
  let B : Y × ℝ →ₗ[ℝ] (X × Y) × ℝ :=
    ((LinearMap.inr ℝ X Y).comp (LinearMap.fst ℝ Y ℝ)).prod (LinearMap.snd ℝ Y ℝ)
  have left (z : X × ℝ) : L (run ps ((J.comp A) z)) = Pyramid f z := by
    simpa [A, Pyramid, g0] using correct ((z.1, 0), z.2)
  obtain ⟨x, hx⟩ := hf V (J.comp A) ps L left
  let a := J ((x, 0), -f x)
  let K := J.comp B
  have second (z : Y × ℝ) : L (run (freeze ps a) (K z)) = Pyramid g z := by
    apply readout
    refine ⟨1, one_pos, fun t ht _ => ?_⟩
    change L (run ps (J ((x, 0), -f x) + t • J ((0, z.1), z.2))) =
      L (run ps (J ((x, 0), -f x))) + _
    rw [← J.map_smul, ← J.map_add, correct, correct]
    have e : -f x + t*z.2 + (f x + t*g z.1) = t*(z.2 + g z.1) := by ring
    simp [Pyramid, hom t z.1 ht, g0, e, mul_max_of_nonneg _ _ ht.le]
  obtain ⟨y, hy⟩ := hg V K (freeze ps a) L second
  obtain ⟨δ, hd, step⟩ := germ ps a (K (y, -g y))
  obtain ⟨t, ht, hδ⟩ := exists_between hd
  refine ⟨(x, t • y), ?_⟩
  have split : J ((x, t • y), -(f x + g (t • y))) = a + t • K (y, -g y) := by
    change _ = J ((x, 0), -f x) + t • J ((0, y), -g y)
    rw [← J.map_smul, ← J.map_add]
    simp [hom t y ht, neg_add, add_comm]
  change s+b ≤ count ps (J ((x, t • y), -(f x + g (t • y))))
  rw [split, (step t ht hδ).2]
  exact Nat.add_le_add hx hy

/-- In a fixed product of price rays the sign cannot switch when
the two arguments are rescaled independently. -/
def Stable (a b : ℝ) : Prop :=
  ∀ r s t u : ℝ, 0 < r → 0 < s → 0 < t → 0 < u →
    0 < r*a + s*b → 0 ≤ t*a + u*b

theorem compatible {a b : ℝ} (h : Stable a b) :
    (0 < a → 0 ≤ b) ∧ (a < 0 → b ≤ 0) := by
  constructor
  · intro ha
    by_contra! hb
    have hab := mul_neg_of_pos_of_neg ha hb
    have := h (-2*b) a (-b) (2*a) (by linarith) ha (by linarith) (by linarith)
      (by linarith)
    linarith
  · intro ha
    by_contra! hb
    have hab := mul_neg_of_neg_of_pos ha hb
    have := h b (-2*a) (2*b) (-a) hb (by linarith) (by linarith) (by linarith)
      (by linarith)
    linarith

/-- The independent-rescaling step in the product saturation proof. -/
theorem separate {α β : Type} {f : α → ℝ} {g : β → ℝ}
    (h : ∀ x y, Stable (f x) (g y))
    (pos : ∃ x y, 0 < f x + g y) (neg : ∃ x y, f x + g y < 0) :
    (∀ x, f x = 0) ∨ (∀ y, g y = 0) := by
  obtain ⟨x, y, hp⟩ := pos
  obtain ⟨u, v, hn⟩ := neg
  by_cases hx : 0 < f x
  · have hv := (compatible (h x v)).1 hx
    have hu : f u < 0 := by linarith
    exact .inr fun z => le_antisymm ((compatible (h u z)).2 hu) ((compatible (h x z)).1 hx)
  · have hy : 0 < g y := by linarith
    have hu : 0 ≤ f u := by
      by_contra! hu
      exact (not_le.mpr hy) ((compatible (h u y)).2 hu)
    have hv : g v < 0 := by linarith
    left
    intro z
    rcases lt_trichotomy (f z) 0 with lt | eq | gt
    · exact False.elim ((not_le.mpr hy) ((compatible (h z y)).2 lt))
    · exact eq
    · exact False.elim ((not_le.mpr hv) ((compatible (h z v)).1 gt))

#print axioms pyramid_bound
#print axioms join_bound
#print axioms product_bound
#print axioms separate
end
end TieSurface
