import Bounds

/-! Record incidence with two different covers.
The earlier WindowLower.count applies to the nonprivate columns alone. -/
open Finset WindowLower
namespace WindowClock

def TwoCover (C : Finset (Finset ℕ)) (fine plain : ℕ → Finset ℕ) (r : ℕ) : Prop :=
  ∀ Y ∈ C, ∀ x ∈ Y, ∀ Z ∈ C, ∀ A : Finset ℕ, A ⊆ Z → A.card ≤ r →
    fine x ⊆ Z.biUnion fine → plain x ⊆ A.biUnion plain → x ∈ Z

def privateAt (fine : ℕ → Finset ℕ) (Y : Finset ℕ) (x : ℕ) : Prop :=
  ∃ i ∈ fine x, ∀ y ∈ Y, i ∈ fine y → y = x

/-- At least half as many fine records as words, or the disjunct price
in plain records. No injectivity of the forgetful map is assumed. -/
theorem splitBound {C : Finset (Finset ℕ)} {M r : ℕ} {fine plain : ℕ → Finset ℕ}
    (size : ∀ X ∈ C, X.card = M) (safe : TwoCover C fine plain r)
    {Y : Finset ℕ} (hy : Y ∈ C) (alt : Replaceable C Y) :
    M ≤ 2 * #(Y.biUnion fine) ∨ min M (r*r) ≤ 2 * #(Y.biUnion plain) := by
  classical
  let P := Y.filter (privateAt fine Y)
  have sub : P ⊆ Y := filter_subset _ _
  have few : #P ≤ #(Y.biUnion fine) := by
    have own : ∀ x ∈ P, ∃ i ∈ fine x, ∀ y ∈ Y, i ∈ fine y → y = x :=
      fun _ hx => (mem_filter.mp hx).2
    choose! f mem uniq using own
    apply card_le_card_of_injOn f
    · exact fun x hx => mem_biUnion.mpr ⟨x,sub hx,mem x hx⟩
    intro x hx y hy eq
    exact uniq y hy x (sub hx) (eq ▸ mem x hx)
  have sep : Apart (Y \ P) (Y.biUnion plain) plain r := by
    intro x hx A inc avoid small
    obtain ⟨xy,np⟩ := mem_sdiff.mp hx
    obtain ⟨Z,hz,ne,ret⟩ := alt x xy
    have pool : A ⊆ Z := by
      intro y ya
      exact ret (mem_erase.mpr ⟨fun e => avoid (e ▸ ya),(mem_sdiff.mp (inc ya)).1⟩)
    have allSteps : fine x ⊆ Z.biUnion fine := by
      intro i hi
      by_contra absent
      apply np
      refine mem_filter.mpr ⟨xy,i,hi,?_⟩
      intro y yy iy
      by_contra diff
      exact absent (mem_biUnion.mpr ⟨y,ret (mem_erase.mpr ⟨diff,yy⟩),iy⟩)
    by_contra! fail
    have links : plain x ⊆ A.biUnion plain := by
      intro i hi
      exact mem_biUnion.mpr (fail i (mem_biUnion.mpr ⟨x,xy,hi⟩) hi)
    have xz := safe Y hy x xy Z hz A pool small allSteps links
    have all : Y ⊆ Z := by
      intro y yy
      by_cases e : y = x
      · exact e.symm ▸ xz
      exact ret (mem_erase.mpr ⟨e,yy⟩)
    exact ne (eq_of_subset_of_card_le all (by rw [size _ hy, size _ hz])).symm
  have total := card_sdiff_add_card_eq_card sub
  rw [size _ hy] at total
  rcases count r _ _ plain sep with many | pairs
  · omega
  · rw [Nat.choose_two_right] at pairs
    have grow := Nat.mul_le_mul (by omega : r ≤ r+2) (by omega : r+1 ≤ r+2-1)
    rw [Nat.mul_succ] at grow
    right
    apply (min_le_right _ _).trans
    by_cases z : r = 0
    · simp [z]
    omega

/-- Padding applies at the physical step level and needs no knowledge
of the phase of the bin grid. -/
theorem laterBin {a b L : ℕ} (pos : 0 < L) (gap : a + L ≤ b) : a / L < b / L := by
  have := Nat.div_le_div_right (c := L) gap
  rwa [Nat.add_div_right a pos] at this

/-- Every link is protected, so the donor and occurrence ordinal
stay aligned even if a step can be reused elsewhere. -/
theorem anchor {A : Type} (path : ℕ → A) (ordinal : ℕ → ℕ) (last : ℕ)
    (start : ordinal 0 = 0)
    (next : ∀ i, i < last → path (i+1) = path i ∧ ordinal (i+1) = ordinal i + 1) :
    ∀ i, i ≤ last → path i = path 0 ∧ ordinal i = i := by
  intro i hi
  induction i with
  | zero => exact ⟨rfl,start⟩
  | succ i ih =>
    obtain ⟨p,q⟩ := next i hi
    obtain ⟨a,b⟩ := ih (by omega)
    exact ⟨p.trans a,q.trans (congrArg Nat.succ b)⟩

#print axioms splitBound
#print axioms laterBin
#print axioms anchor
end WindowClock
