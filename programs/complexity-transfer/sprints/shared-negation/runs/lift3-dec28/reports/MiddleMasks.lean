import Mathlib.Tactic

/-! Arithmetic and linear implications for the tests with a bounded nullity.
    The existence of the positive circuits is a hypothesis. -/
namespace LiftThree.MiddleMasks

def base (x h : ℕ) := x / h * h

theorem grid (x h : ℕ) (hh : 0 < h) :
    base x h ≤ x ∧ x < base x h + h := by
  have := Nat.mod_lt x hh
  have := Nat.mod_add_div x h
  unfold base
  rw [Nat.mul_comm]
  omega

/-- The guard wins even at the first threshold and on a truncated window. -/
theorem correct_guess {x n r R g h : ℕ} (hlo : n ≤ x) (hhi : x < n + g)
    (hr : r ≤ x) (hr' : r ≤ R + n) (hg : 0 < g) (hh : g ≤ h) :
    let q := base (n-r) h
    q ≤ n ∧ R + n - r + h ≤ R + q + 2*h ∧
      (q-h = 0 ∨ q-h+h ≤ x-r) ∧ x-r ≤ q-h+3*h := by
  have := grid (n-r) h (by omega)
  dsimp
  omega

/-- Any index left live by the complementary tests has bounded excess. -/
theorem admitted {x n r R g h q : ℕ} (hhi : x < n + g) (hh : g ≤ h) (hg : 0 < g)
    (hp : R + n - r < R + q + 3*h) : x-r < q-h+5*h := by
  omega

/-- A single large accepting index witnesses failure. -/
theorem one_index {R d q h : ℕ} (hh : 0 < h) (large : R + q*h + 3*h ≤ d) :
    ∃ i : ℕ, q ≤ i ∧ R + 2*h + i*h + h ≤ d ∧ d < R + 2*h + i*h + 2*h := by
  refine ⟨(d-(R+3*h))/h, ?_⟩
  have hq := grid (d-(R+3*h)) h hh
  unfold base at hq
  have qi : q ≤ (d-(R+3*h))/h := (Nat.le_div_iff_mul_le hh).mpr (by omega)
  omega

/-- Rank preservation on the selected columns and the target suffices. -/
theorem preserve_target {A B : Type*} (p : A → B) (D : Set A) (t : A)
    (hinj : Set.InjOn p (insert t D)) :
    p t ∈ p '' D ↔ t ∈ D := by
  constructor
  · rintro ⟨z, hz, heq⟩
    have : z = t := hinj (Set.mem_insert_of_mem _ hz) (Set.mem_insert _ _) heq
    exact this ▸ hz
  · exact fun ht => ⟨t,ht,rfl⟩

/-- A surjective restriction adjusts any one witness without leaving its fiber. -/
theorem clear_rows {V W U : Type*} [AddCommGroup V] [AddCommGroup W]
    [AddCommGroup U] (a : V →+ W) (f : V →+ U) (t : W) (z : V)
    (hz : a z = t) (h : ∀ u, ∃ v, a v = 0 ∧ f v = u) :
    ∃ x, a x = t ∧ f x = 0 := by
  obtain ⟨v, hv, hu⟩ := h (-(f z))
  exact ⟨z+v, by rw [map_add,hv,hz,add_zero], by rw [map_add,hu,add_neg_cancel]⟩

/-- Only the bottom coordinates constrain a lift with freely available units. -/
theorem lifted {X V W : Type*} [AddCommGroup V] (a : X → W) (f : X → V)
    (t : W) (u : V) (ok : X → Prop) :
    (∃ x v, ok x ∧ (f x + v, a x) = (u, t)) ↔ ∃ x, ok x ∧ a x = t := by
  constructor
  · rintro ⟨x, v, hx, e⟩
    exact ⟨x,hx,congrArg Prod.snd e⟩
  · rintro ⟨x, hx, e⟩
    exact ⟨x, u - f x, hx, Prod.ext (add_sub_cancel _ _) e⟩

/-- The extra free coordinates shift the nullity into the specified interval. -/
theorem dimensions {a x r h g M : ℕ} (ha : a ≤ x) (hh : x < a + g) (hg : g ≤ h)
    (hr : r ≤ x) (hn : x - r ≤ 6*h) (hm : a + h ≤ M) :
    let k := M - a - h
    M ≤ k + x + h ∧ k + x + h < M + g ∧
    (k + x + h) - (k+r) = x - r + h ∧
    h ≤ (k+x+h) - (k+r) ∧ (k+x+h) - (k+r) ≤ 7*h ∧
    (M+2*h) - (k+r) ≤ 9*h := by
  dsimp
  omega

#print axioms grid
#print axioms correct_guess
#print axioms admitted
#print axioms one_index
#print axioms preserve_target
#print axioms clear_rows
#print axioms lifted
#print axioms dimensions
end LiftThree.MiddleMasks
