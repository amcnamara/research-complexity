import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Tactic.Linarith

/-! Finite sample check for the mode charges. No assumption on ties or on
    the outcome of a secant that does not coincide with a mode slope. -/

namespace ModeCheck

variable {ι : Type*}

/-- Endpoint dominance extends to every intermediate sample. -/
theorem between (a b c d x y z : ℝ) (xy : x ≤ y) (yz : y ≤ z)
    (left : c + x*d ≤ a + x*b) (right : c + z*d ≤ a + z*b) :
    c + y*d ≤ a + y*b := by
  rcases le_total d b with db | bd
  · linarith only [left, mul_nonneg (sub_nonneg.mpr xy) (sub_nonneg.mpr db)]
  · linarith only [right, mul_nonneg (sub_nonneg.mpr yz) (sub_nonneg.mpr bd)]

/-- The witnesses can be chosen independently at every sample. A repeated
    witness supplies an exact *adjacent* difference, even for tied endpoints. -/
theorem sample (S : Finset ι) (h : ℕ) (a b : ι → ℝ) (v : ℕ → ℝ)
    (small : S.card ≤ h)
    (upper : ∀ j ≤ h, ∀ i, a i + (j : ℝ)*b i ≤ v j)
    (realized : ∀ j ≤ h, ∃ i ∈ S, a i + (j : ℝ)*b i = v j) :
    ∃ j < h, ∃ i ∈ S, v (j+1) - v j = b i := by
  classical
  have witnesses : ∀ j : ℕ, ∃ i, i ∈ S ∧ a i + (↑(min j h) : ℝ)*b i = v (min j h) :=
    fun j => realized _ (min_le_right j h)
  obtain ⟨w, hw⟩ := Classical.axiomOfChoice witnesses
  have eq (j : ℕ) (hj : j ≤ h) : a (w j) + (j : ℝ)*b (w j) = v j := by
    simpa only [min_eq_left hj] using (hw j).2
  have step (j l : ℕ) (jl : j < l) (lh : l ≤ h) (same : w j = w l) :
      ∃ t < h, ∃ i ∈ S, v (t+1) - v t = b i := by
    have jh : j ≤ h := le_trans jl.le lh
    have j1 : j + 1 ≤ l := jl
    have jh1 := le_trans j1 lh
    obtain ⟨u, _, hu⟩ := realized _ jh1
    have left := upper j jh u
    have right := upper l lh u
    rw [← eq j jh] at left
    rw [← eq l lh, ← same] at right
    have dom := between (a (w j)) (b (w j)) (a u) (b u) (j : ℝ) (↑(j+1 : ℕ)) (l : ℝ)
      (Nat.cast_le.mpr (Nat.le_succ j)) (Nat.cast_le.mpr j1) left right
    rw [hu] at dom
    have e := le_antisymm (upper _ jh1 (w j)) dom
    refine ⟨j, jh1, w j, (hw j).1, ?_⟩
    rw [← e, ← eq j jh, Nat.cast_add, Nat.cast_one]
    linarith only
  have count : S.card < (Finset.range (h+1)).card := by
    rw [Finset.card_range]
    exact Nat.lt_succ_of_le small
  obtain ⟨j, hj, l, hl, ne, same⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to (f := w) count (fun j _ => (hw j).1)
  rcases lt_or_gt_of_ne ne with jl | lj
  · exact step j l jl (Nat.le_of_lt_succ (Finset.mem_range.mp hl)) same
  · exact step l j lj (Nat.le_of_lt_succ (Finset.mem_range.mp hj)) same.symm

/-- Round h+1 takes samples 0 through h+1, then goes from residual
    deductions r (h+1) to r h. The tilt bound is strict against both
    the cutoff and a full deduction. Only an exact slope has to force
    a full deduction. All other increases are unrestricted. -/
theorem chargeAll (S : Finset ι) (k : ℕ) (f : ι → ℝ) (F band full : ℝ)
    (r b : ℕ → ι → ℝ) (v : ℕ → ℕ → ℝ)
    (bandPos : 0 < band) (fullPos : 0 < full)
    (small : S.card ≤ k)
    (contains : ∀ i, F - band < f i → i ∈ S)
    (bound : ∀ i, f i ≤ F)
    (nonneg : ∀ h ≤ k, ∀ i, 0 ≤ r h i)
    (incr : ∀ h < k, ∀ i, r (h+1) i ≤ r h i)
    (tilt : ∀ h < k, ∀ j ≤ h+1, ∀ i,
      0 ≤ (j : ℝ)*b (h+1) i ∧ (j : ℝ)*b (h+1) i < min band full)
    (upper : ∀ h < k, ∀ j ≤ h+1, ∀ i,
      f i - r (h+1) i + (j : ℝ)*b (h+1) i ≤ v (h+1) j)
    (atMax : ∀ h < k, ∀ j ≤ h+1, ∃ i,
      f i - r (h+1) i + (j : ℝ)*b (h+1) i = v (h+1) j)
    (exactRead : ∀ h < k, ∀ j < h+1, ∀ i,
      v (h+1) (j+1) - v (h+1) j = b (h+1) i → full ≤ r h i) :
    ∀ w, f w = F → 0 < r 0 w := by
  classical
  intro w wins
  by_contra! unpaid
  have low : ∀ h ≤ k, r h w ≤ 0 := by
    intro h hk
    induction h with
    | zero => exact unpaid
    | succ h ih => exact (incr h hk w).trans (ih (Nat.le_of_succ_le hk))
  let live (h : ℕ) := S.filter (fun i => r h i < full)
  have drop (h : ℕ) (hk : h < k) (ih : (live (h+1)).card ≤ h+1) :
      (live h).card ≤ h := by
    have witness (j : ℕ) (jh : j ≤ h+1) :
        ∃ i ∈ live (h+1), f i - r (h+1) i + (j : ℝ)*b (h+1) i = v (h+1) j := by
      obtain ⟨i, hi⟩ := atMax h hk j jh
      have key : F ≤ v (h+1) j := by
        linarith only [upper h hk j jh w, wins, low (h+1) hk, (tilt h hk j jh w).1]
      obtain ⟨near, light⟩ := lt_min_iff.mp (tilt h hk j jh i).2
      refine ⟨i, Finset.mem_filter.mpr ⟨contains i ?_, ?_⟩, hi⟩
      · linarith only [key, hi, near, nonneg (h+1) hk i]
      · linarith only [key, hi, light, bound i]
    obtain ⟨j, hj, i, ilive, value⟩ :=
      sample (live (h+1)) (h+1) (fun i => f i - r (h+1) i) (b (h+1)) (v (h+1))
        ih (upper h hk) witness
    have sub : live h ⊆ live (h+1) := by
      intro u hu
      obtain ⟨mem, lt⟩ := Finset.mem_filter.mp hu
      exact Finset.mem_filter.mpr ⟨mem, lt_of_le_of_lt (incr h hk u) lt⟩
    have gone : i ∉ live h := by
      intro mem
      exact (not_lt.mpr (exactRead h hk j hj i value)) (Finset.mem_filter.mp mem).2
    have strict := (Finset.ssubset_iff_of_subset sub).mpr ⟨i, ilive, gone⟩
    exact Nat.le_of_lt_succ (lt_of_lt_of_le (Finset.card_lt_card strict) ih)
  have start : (live k).card ≤ k :=
    (Finset.card_le_card (Finset.filter_subset _ _)).trans small
  have empty : (live 0).card ≤ 0 :=
    Nat.decreasingInduction (motive := fun h _ => (live h).card ≤ h)
      drop start (Nat.zero_le k)
  have remains : w ∈ live 0 := Finset.mem_filter.mpr
    ⟨contains w (by linarith only [wins, bandPos]), lt_of_le_of_lt unpaid fullPos⟩
  exact (not_lt.mpr empty) (Finset.card_pos.mpr ⟨w, remains⟩)

/-- For two close names the centre winner itself must give an exact
    secant on at least one side. Otherwise the winners on either side
    would be distinct from the centre and from one another. -/
theorem opposite (S : Finset ι) (f shift : ι → ℝ) (F band left right : ℝ)
    (positive : 0 < band) (small : S.card ≤ 2)
    (contains : ∀ i, F - band < f i → i ∈ S)
    (bound : ∀ i, f i ≤ F)
    (spread : ∀ i j, shift i - shift j < band)
    (minus : ∀ i, f i - shift i ≤ left)
    (plus : ∀ i, f i + shift i ≤ right)
    (atMinus : ∃ i, f i - shift i = left)
    (atPlus : ∃ j, f j + shift j = right) :
    ∀ w, f w = F → F - left = shift w ∨ right - F = shift w := by
  classical
  intro w win
  obtain ⟨i, hi⟩ := atMinus
  obtain ⟨j, hj⟩ := atPlus
  have hw := contains w (by linarith only [win, positive])
  have lo := minus w
  have up := plus w
  have low := contains i (by linarith only [hi, lo, win, spread w i])
  have high := contains j (by linarith only [hj, up, win, spread j w])
  by_cases iw : i = w
  · subst i
    left
    linarith only [hi, win]
  by_cases jw : j = w
  · subst j
    right
    linarith only [hj, win]
  have one : (S.erase w).card ≤ 1 := by
    rw [Finset.card_erase_of_mem hw]
    exact Nat.sub_le_sub_right small 1
  have same := Finset.card_le_one.mp one i (Finset.mem_erase.mpr ⟨iw, low⟩)
    j (Finset.mem_erase.mpr ⟨jw, high⟩)
  subst j
  left
  linarith only [lo, up, hi, hj, win, bound i]

#print axioms opposite
#print axioms chargeAll

#print axioms between
#print axioms sample

end ModeCheck
