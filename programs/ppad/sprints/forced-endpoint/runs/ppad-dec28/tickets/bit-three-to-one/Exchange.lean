import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Count the exchanges covered by small sets of observed vertex names. The accompanying
proof obtains "sees" and "replay" from graph completions and deterministic tests.
The type A consists of the distinguished source and the active red labels only.
-/
namespace EndpointExchange
open Finset Equiv
open scoped Classical
noncomputable section

variable {A : Type} [DecidableEq A] (s : A)

def change (f : Perm A) (r : A) : Perm A :=
  (swap (f.symm s) r).trans f

theorem newRoot (f : Perm A) (r : A) : (change s f r).symm s = r := by
  rw [Equiv.symm_apply_eq]
  simp [change]

theorem twice (f : Perm A) (r : A) : change s (change s f r) (f.symm s) = f := by
  rw [change, newRoot, swap_comm r (f.symm s)]
  ext a
  simp [change]

theorem valid (f : Perm A) (hf : f s ≠ s) (r : A) (hr : r ≠ s) :
    change s f r s ≠ s := by
  have hs : s ≠ f.symm s := by
    intro h
    exact hf (f.symm_apply_eq.mp h.symm).symm
  simp only [change, Equiv.trans_apply, swap_apply_of_ne_of_ne hs hr.symm, hf, ne_eq,
    not_false_eq_true]

abbrev Pair (A : Type) := Σ _ : Perm A, A

def flip (p : Pair A) : Pair A := ⟨change s p.1 p.2, p.1.symm s⟩

theorem involution (p : Pair A) : flip s (flip s p) = p := by
  simp only [flip, twice, newRoot]

variable [Fintype A]

def controls : Finset (Perm A) := univ.filter (fun f : Perm A => f s ≠ s)
def options (f : Perm A) := (univ.erase s).erase (f.symm s)

variable (Q : Perm A → Finset A)

def marks (f : Perm A) := ((Q f).erase (f.symm s)) ∪ ((Q f).image f.symm)

omit [Fintype A] in
theorem marked (f : Perm A) (r : A) (hr : r ≠ f.symm s) :
    r ∈ marks s Q f ↔ r ∈ Q f ∨ f r ∈ Q f := by
  rw [marks, mem_union, mem_erase, and_iff_right hr, mem_image]
  refine or_congr Iff.rfl ⟨?_, fun h => ⟨f r, h, f.symm_apply_apply r⟩⟩
  rintro ⟨y, hy, h⟩
  rwa [← (f.symm_apply_eq.mp h)]

theorem exchangeBound
    (other : ∃ a : A, a ≠ s)
    (d : ℕ) (small : ∀ f : Perm A, f s ≠ s → (Q f).card ≤ d)
    (sees : ∀ f : Perm A, f s ≠ s → f.symm s ∈ Q f)
    (replay : ∀ (f : Perm A) (r : A), f s ≠ s → r ≠ s → r ≠ f.symm s →
      r ∉ Q f → f r ∉ Q f →
      f.symm s ∉ Q (change s f r) → f r ∉ Q (change s f r) →
      Q f = Q (change s f r)) :
    Fintype.card A ≤ 4 * d := by
  have good (f : Perm A) : f ∈ controls s ↔ f s ≠ s := by simp [controls]
  have pos : 0 < (controls s).card := by
    obtain ⟨a, ha⟩ := other
    exact card_pos.mpr ⟨swap s a, (good _).mpr (by simpa using ha)⟩
  let all : Finset (Pair A) := (controls s).sigma (options s)
  let paid : Finset (Pair A) := (controls s).sigma (marks s Q)
  have cover : all ⊆ paid ∪ paid.image (flip s) := by
    rintro ⟨f, r⟩ hp
    obtain ⟨hf, hr⟩ := mem_sigma.mp hp
    have h := (good f).mp hf
    have hrt : r ≠ f.symm s := (mem_erase.mp hr).1
    have hrs : r ≠ s := (mem_erase.mp (mem_erase.mp hr).2).1
    apply mem_union.mpr
    by_cases hm : r ∈ marks s Q f
    · exact Or.inl (mem_sigma.mpr ⟨hf, hm⟩)
    right
    refine mem_image.mpr ⟨flip s ⟨f,r⟩, ?_, involution s ⟨f,r⟩⟩
    refine mem_sigma.mpr ⟨(good _).mpr (valid s f h r hrs), ?_⟩
    change f.symm s ∈ marks s Q (change s f r)
    rw [marked s Q _ _ (by rw [newRoot]; exact hrt.symm)]
    have hu : change s f r (f.symm s) = f r := by simp [change]
    rw [hu]
    have hn := not_or.mp (mt (marked s Q f r hrt).mpr hm)
    by_contra bad
    have hn' := not_or.mp bad
    have eq := replay f r h hrs hrt hn.1 hn.2 hn'.1 hn'.2
    exact hn'.1 (eq ▸ sees f h)
  have sizeAll : all.card = (controls s).card * (Fintype.card A - 2) := by
    have count (f : Perm A) (hf : f ∈ controls s) :
        (options s f).card = Fintype.card A - 2 := by
      have ht : f.symm s ≠ s := by
        intro h
        exact (good f).mp hf (f.symm_apply_eq.mp h).symm
      rw [options, card_erase_of_mem (by simpa using ht),
        card_erase_of_mem (mem_univ s), card_univ]
      omega
    unfold all
    rw [card_sigma, sum_congr rfl count, sum_const, Nat.nsmul_eq_mul]
  have sizePaid : paid.card ≤ (controls s).card * (2 * d - 1) := by
    unfold paid
    rw [card_sigma]
    refine le_trans (sum_le_card_nsmul _ _ (2*d-1) ?_) (le_refl _)
    intro f hf
    have h := (good f).mp hf
    have first := card_erase_add_one (sees f h)
    have second : ((Q f).image f.symm).card ≤ (Q f).card := card_image_le
    have bound := small f h
    unfold marks
    apply (card_union_le _ _).trans
    omega
  have total : all.card ≤ (controls s).card * ((2*d-1) + (2*d-1)) := by
    rw [Nat.mul_add]
    exact (card_le_card cover).trans ((card_union_le _ _).trans
      (Nat.add_le_add sizePaid (card_image_le.trans sizePaid)))
  rw [sizeAll] at total
  have cancel := Nat.le_of_mul_le_mul_left total pos
  obtain ⟨f, hf⟩ := card_pos.mp pos
  have h := (good f).mp hf
  have one := card_pos.mpr (show (Q f).Nonempty from ⟨_, sees f h⟩)
  have := small f h
  omega

#print axioms involution
#print axioms exchangeBound
end
end EndpointExchange
