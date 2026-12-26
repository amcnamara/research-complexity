import Std

/-! Pointwise correctness of the positive tests in the ROOT transfer.
    The variables u and t are the local and complementary weights.
    Gates and costs are accounted for in the accompanying argument. -/
namespace RootBands

def exposed (m a u t : Nat) (test : Nat → Prop) : Prop :=
  ∃ s, s ≤ m ∧ s ≤ u ∧ a ≤ s + t ∧ test s

theorem interval {m a d u t : Nat} {target : Prop} {test : Nat → Prop}
    (localBound : u ≤ m) (low : a ≤ u + t) (high : u + t < a + d)
    (correct : ∀ s, s ≤ u → u < s + d → (test s ↔ target)) :
    exposed m a u t test ↔ target := by
  constructor
  · rintro ⟨s, _, le, enough, yes⟩
    exact (correct s le (by omega)).mp yes
  · intro yes
    exact ⟨u, localBound, Nat.le_refl _, low,
           (correct u (Nat.le_refl _) (by omega)).mpr yes⟩

/-- The same positive comparisons pick one term on an exact sum of two ranks.
    The local answer is required to agree only at the true local rank. -/
theorem rank {m j u t : Nat} {target : Prop} {test : Nat → Prop}
    (localBound : u ≤ m) (onLevel : u + t = j) (correct : test u ↔ target) :
    exposed m j u t test ↔ target := by
  apply interval (d := 1) localBound (by omega) (by omega)
  intro s hs h
  have eq : s = u := by omega
  exact eq.symm ▸ correct

/-- Padding by constant bits moves an arbitrary local interval into the middle.
    base counts the ones already forced outside, free counts unused inputs. -/
theorem translate {base free mid m a d : Nat} (left : base + m ≤ mid)
    (right : mid ≤ base + free) (start : a ≤ m) :
    ∃ z ≤ free, ∀ w : Nat,
      (a ≤ w ∧ w < a + d) ↔
      (mid ≤ w + base + z ∧ w + base + z < mid + d) := by
  exact ⟨mid - (base + a), by omega, by intro w; omega⟩

/-- The OR of pair guards is a threshold even below the selected level.
    There are k + r - 1 possible indices, with a unique pair at equality. -/
theorem pairCuts (k r i j : Nat) (hi : i < k) (hj : j < r) :
    i + j < k + r - 1 ∧
    (∀ l, (∃ x < k, ∃ y < r, x + y = l ∧ x ≤ i ∧ y ≤ j) ↔ l ≤ i + j) ∧
    (∀ x y, x + y = i + j → x ≤ i → y ≤ j → x = i ∧ y = j) := by
  refine ⟨by omega, ?_, by intros; omega⟩
  intro l
  constructor
  · rintro ⟨x, _, y, _, h, hx, hy⟩
    omega
  · intro h
    exact ⟨min i l, by omega, l - i, by omega, by omega, by omega, by omega⟩

def edges (x : Nat) := x * (x - 1) / 2

theorem edge_half {x w : Nat} (small : 3 * x ≤ 2 * w) :
    edges x ≤ edges w / 2 := by
  have sub : 3 * (x - 1) ≤ 2 * (w - 1) := by omega
  have h := Nat.mul_le_mul small sub
  have left : 3 * x * (3 * (x - 1)) = (3 * 3) * (x * (x - 1)) := by ac_rfl
  have right : 2 * w * (2 * (w - 1)) = (2 * 2) * (w * (w - 1)) := by ac_rfl
  rw [left, right] at h
  unfold edges
  omega

/-- The filler cannot reach the new threshold. The minimum fixed weight
    plus the full old graph is below the middle, and the maximum fixed
    weight alone reaches the middle. Both rounding cases are included. -/
theorem nativeMargin (v w : Nat) (vmin : 3 ≤ v) (large : 4 * v ≤ w) :
    let k := (v + 1) / 2
    let K := (w + 1) / 2
    let a := K - k
    a + k = K ∧ a + 1 < K ∧ a + v ≤ w ∧
      edges (a + v) ≤ edges w / 2 ∧ edges w / 2 ≤ edges w - edges (w - a) := by
  dsimp
  refine ⟨by omega, by omega, by omega, edge_half (by omega), ?_⟩
  have bound := edge_half (w := w) (x := w - ((w + 1) / 2 - (v + 1) / 2)) (by omega)
  omega

#print axioms pairCuts
#print axioms edge_half
#print axioms nativeMargin
#print axioms interval
#print axioms rank
#print axioms translate

end RootBands
