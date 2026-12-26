import CslibFrontier.Foundations.Combinatorics.Expander.GabberGalil

/-! Expansion of the torus with four forward moves, counting a crossing in either
direction. The labels and multiplicities in these sums matter at small moduli. -/

namespace ConnectedHost

open Finset Cslib.RotationMap

abbrev Labels (t : ℕ) := ZMod t × ZMod t

variable {t : ℕ} [NeZero t]

def flip (A : Finset (Labels t)) (u v : Labels t) : ℕ :=
  if u ∈ A ↔ v ∈ A then 0 else 1

def crossings (A : Finset (Labels t)) :=
  ∑ d : Fin 4, ∑ v, flip A v (gabberGalilMove t d v)

theorem torus_cut (A : Finset (Labels t))
    (hs : 2 * A.card ≤ Fintype.card (Labels t)) :
    A.card ≤ 6 * crossings A := by
  let a : ℝ := Fintype.card (Labels t)
  let s : ℝ := A.card
  have ha : 0 < a := by exact Nat.cast_pos.mpr Fintype.card_pos
  have hs' : 2 * s ≤ a := by dsimp [s, a]; exact_mod_cast hs
  let g (v : Labels t) : ℝ := (if v ∈ A then a else 0) - s
  have hg : ∑ v, (g v : ℂ) = 0 := by
    rw [← Complex.ofReal_sum]
    have hz : ∑ v, g v = 0 := by
      simp [g, sum_sub_distrib, sum_ite_mem, s, a, mul_comm]
    rw [hz, Complex.ofReal_zero]
  have h := sum_norm_sq_le_gabberGalil (fun v => (g v : ℂ)) hg
  have mass (v : Labels t) :
      ‖(g v : ℂ)‖ ^ 2 = (if v ∈ A then a ^ 2 - 2 * s * a else 0) + s ^ 2 := by
    rw [Complex.norm_real, Real.norm_eq_abs, sq_abs]
    by_cases hv : v ∈ A <;> simp [g, hv]
    ring
  have jump (v w : Labels t) :
      ‖(g w : ℂ) - (g v : ℂ)‖ ^ 2 = (flip A v w : ℝ) * a ^ 2 := by
    rw [← Complex.ofReal_sub, Complex.norm_real, Real.norm_eq_abs, sq_abs]
    by_cases hv : v ∈ A <;> by_cases hw : w ∈ A <;> simp [flip, hv, hw, g]
    ring
  have lhs : ∑ v, ‖(g v : ℂ)‖ ^ 2 = a * s * (a - s) := by
    simp only [mass, sum_add_distrib, sum_ite_mem, univ_inter, sum_const, card_univ,
      nsmul_eq_mul]
    dsimp [s, a]
    ring
  rw [lhs] at h
  simp only [jump, ← sum_mul, ← Nat.cast_sum] at h
  change a * s * (a - s) ≤ 3 * ((crossings A : ℝ) * a ^ 2) at h
  have hu : 0 ≤ a * s := mul_nonneg ha.le (Nat.cast_nonneg _)
  have he : s * a ^ 2 ≤ 6 * (crossings A : ℝ) * a ^ 2 := by
    linarith [mul_le_mul_of_nonneg_left hs' hu]
  have := le_of_mul_le_mul_right he (sq_pos_of_pos ha)
  dsimp [s] at this
  exact_mod_cast this

/-- Orient the cut so at most half of the cycle representatives lie on its chosen
side A. Each touched cycle has either a representative there or a split. Each
torus crossing with neither endpoint split crosses at its actual ports. -/
theorem cycle_cut (A : Finset (Labels t))
    (hs : 2 * A.card ≤ Fintype.card (Labels t))
    (vol p inner : Labels t → ℕ) (port : Fin 4 → Labels t → ℕ)
    (hv : ∀ v, vol v ≤ 136 * ((if v ∈ A then 1 else 0) + p v))
    (hi : ∀ v, 2 * p v ≤ inner v)
    (he : ∀ d v, flip A v (gabberGalilMove t d v) ≤
        port d v + p v + p (gabberGalilMove t d v)) :
    ∑ v, vol v ≤ 3332 * ((∑ v, inner v) + ∑ d, ∑ v, port d v) := by
  have h1 : ∑ v, vol v ≤ 136 * (A.card + ∑ v, p v) := by
    have h := sum_le_sum (s := univ) fun v _ => hv v
    simpa only [← mul_sum, sum_add_distrib, sum_ite_mem, univ_inter, sum_const,
      smul_eq_mul, mul_one] using h
  have h2 : 2 * ∑ v, p v ≤ ∑ v, inner v := by
    rw [mul_sum]
    exact sum_le_sum (fun v _ => hi v)
  have h3 : crossings A ≤ (∑ d, ∑ v, port d v) + 8 * ∑ v, p v := by
    unfold crossings
    refine le_trans (sum_le_sum (s := univ) (fun d _ =>
      sum_le_sum (s := univ) (fun v _ => he d v))) ?_
    simp only [sum_add_distrib, Equiv.sum_comp, sum_const, card_univ, Fintype.card_fin,
      smul_eq_mul]
    apply le_of_eq
    ring
  have := torus_cut A hs
  omega

def disagree (x y : Bool) : ℕ := if x = y then 0 else 1

/-- Traverse the listed vertices between two ends, including the final edge. -/
def changes (x z : Bool) : List Bool → ℕ
  | [] => disagree x z
  | y :: ys => disagree x y + changes y z ys

lemma detour (a b c : Bool) :
    disagree a c ≤ disagree a b + disagree b c := by
  cases a <;> cases b <;> cases c <;> decide

lemma ends (x z : Bool) (l : List Bool) : disagree x z ≤ changes x z l := by
  induction l generalizing x with
  | nil => exact le_rfl
  | cons y ys ih =>
    exact le_trans (detour x y z) (Nat.add_le_add_left (ih y) _)

lemma visit (x y z : Bool) (l : List Bool) (h : y ∈ l) :
    disagree x y + disagree y z ≤ changes x z l := by
  induction l generalizing x with
  | nil => simp at h
  | cons b bs ih =>
    rw [changes]
    rcases List.mem_cons.mp h with rfl | h
    · exact Nat.add_le_add_left (ends y z bs) _
    · have := ih b h
      have := detour x b y
      omega

def splitCost (x : Bool) (l : List Bool) : ℕ :=
  if (!x) ∈ l then 1 else 0

lemma split_edges (x : Bool) (l : List Bool) :
    2 * splitCost x l ≤ changes x x l := by
  unfold splitCost
  split
  next h =>
    have := visit x (!x) x l h
    cases x <;> simpa [disagree] using this
  next => simp

lemma moved (x y : Bool) (l : List Bool) (h : y ∈ l) :
    disagree x y ≤ splitCost x l := by
  cases x <;> cases y <;> simp [disagree, splitCost, h]

lemma volume (x : Bool) (l : List Bool) (hl : l.length < 136) :
    (x :: l).count true ≤ 136 * ((if x then 1 else 0) + splitCost x l) := by
  have h := List.count_le_length (a := true) (l := x :: l)
  rw [List.length_cons] at h
  cases x
  · by_cases h' : true ∈ l
    · simpa [splitCost, h'] using (show (false :: l).count true ≤ 136 from by omega)
    · simp [splitCost, h', List.count_eq_zero_of_not_mem h']
  · simp only [ite_true]
    omega

/-- Read each cycle as the color of L0 followed by the rest of its cyclic word.
Each port has its actual color in that word. In the conclusion, only the cycle
edges and the four labelled shear edges per cycle are counted. -/
theorem port_cut (A : Finset (Labels t))
    (hs : 2 * A.card ≤ Fintype.card (Labels t))
    (tail : Labels t → List Bool) (hl : ∀ v, (tail v).length < 136)
    (out inc : Fin 4 → Labels t → Bool)
    (ho : ∀ d v, out d v ∈ tail v) (hi : ∀ d v, inc d v ∈ tail v) :
    (∑ v, (decide (v ∈ A) :: tail v).count true) ≤ 3332 *
      ((∑ v, changes (decide (v ∈ A)) (decide (v ∈ A)) (tail v)) +
       ∑ d : Fin 4, ∑ v, disagree (out d v) (inc d (gabberGalilMove t d v))) := by
  apply cycle_cut A hs _ (fun v => splitCost (decide (v ∈ A)) (tail v))
  · intro v
    simpa using volume (decide (v ∈ A)) _ (hl v)
  · intro v
    apply split_edges
  · intro d v
    generalize gabberGalilMove t d v = w
    have h1 := moved (decide (v ∈ A)) _ _ (ho d v)
    have h2 := moved (decide (w ∈ A)) _ _ (hi d w)
    have h3 := detour (decide (v ∈ A)) (out d v) (decide (w ∈ A))
    have h4 := detour (out d v) (inc d w) (decide (w ∈ A))
    have eq1 : flip A v w = disagree (decide (v ∈ A)) (decide (w ∈ A)) := by
      simp [flip, disagree]
    have eq2 : disagree (decide (w ∈ A)) (inc d w) = disagree (inc d w) (decide (w ∈ A)) := by
      simp [disagree, eq_comm]
    rw [eq1]
    rw [eq2] at h2
    omega

/-- On a path with ports at positions 0, 2 and 4, the perfect matching equations
force exactly one external match and determine every internal edge. -/
theorem five_path (x y z h i j k : ℕ) :
    (x + h = 1 ∧ h + i = 1 ∧ i + y + j = 1 ∧ j + k = 1 ∧ k + z = 1) ↔
    (x + y + z = 1 ∧ h = 1 - x ∧ i = x ∧ j = z ∧ k = 1 - z) := by
  omega

/-- Center the source layer b by choosing z optional neutral edges. -/
theorem placement (m a r b w : ℕ) (hm : 17 * a ≤ m) (hr : r ≤ a)
    (hb : b ≤ 3 * r) (hw : w = 3 * m / 2 ∨ w = (3 * m + 1) / 2) :
    ∃ z : ℕ, z ≤ m - 7 * a ∧ m + 3 * a + (a - r) + z + b = w := by
  use w - (m + 3 * a + (a - r) + b)
  omega

end ConnectedHost

#print axioms ConnectedHost.torus_cut
#print axioms ConnectedHost.cycle_cut
#print axioms ConnectedHost.port_cut
#print axioms ConnectedHost.five_path
#print axioms ConnectedHost.placement
