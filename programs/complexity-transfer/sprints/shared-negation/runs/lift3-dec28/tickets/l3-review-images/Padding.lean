import Wires
import Mathlib.Tactic

/-! Use a single positive decision on a padded interval. Permissions on
new zero columns are supplied by the leaf signals of one common selector. -/
namespace ImageReview
open IndependentReview Finset

noncomputable def padding (n g h x : ℕ) : Finset ℕ := by
  classical
  exact (range n).filter fun i =>
    ∃ j < 1 + n/g, route h (x/g) h j ∧ i < n - g*j

theorem padCount {n g h x : ℕ} (hx : x ≤ n)
    (fits : 1 + n/g ≤ 2^h) :
    (padding n g h x).card = n - g*(x/g) := by
  classical
  have bound : x/g < 1 + n/g := by
    have : x/g ≤ n/g := Nat.div_le_div_right hx
    omega
  have eq : padding n g h x = range (n - g*(x/g)) := by
    ext i
    simp only [padding, mem_filter, mem_range]
    rw [selected _ _ _ bound fits (fun j => i < n - g*j)]
    omega
  rw [eq, card_range]

theorem weight {n g h x : ℕ} (hx : x ≤ n)
    (fits : 1 + n/g ≤ 2^h) :
    x + (padding n g h x).card = n + x % g := by
  rw [padCount hx fits]
  have := Nat.mod_add_div x g
  omega

variable {V : Type*} [AddCommGroup V] [Module (ZMod 2) V]

def padded (s : Set V) (t : Finset ℕ) : Set V :=
  s ∪ (fun _ : ℕ => (0 : V)) '' (↑t : Set ℕ)

theorem sameSpan (s : Set V) (t : Finset ℕ) :
    Submodule.span (ZMod 2) (padded s t) = Submodule.span (ZMod 2) s := by
  apply le_antisymm
  · rw [Submodule.span_le]
    rintro y (hy | ⟨i,_,rfl⟩)
    · exact Submodule.subset_span hy
    · exact Submodule.zero_mem _
  · exact Submodule.span_mono (Set.subset_union_left)

theorem useOnce {n g h x : ℕ} (hx : x ≤ n) (hg : 0 < g)
    (fits : 1 + n/g ≤ 2^h) (s : Set V) (v : V) (output : Finset ℕ → Prop)
    (interval : ∀ t ⊆ range n, n ≤ x+t.card → x+t.card < n+g →
      (output t ↔ v ∈ Submodule.span (ZMod 2) (padded s t))) :
    output (padding n g h x) ↔ v ∈ Submodule.span (ZMod 2) s := by
  classical
  have sub : padding n g h x ⊆ range n := filter_subset _ _
  have := weight hx fits
  have := Nat.mod_lt x hg
  rw [interval _ sub (by omega) (by omega), sameSpan]

#print axioms padCount
#print axioms weight
#print axioms sameSpan
#print axioms useOnce
end ImageReview
