import Decode

/-!
Positive decoding with possible omissions, on the whole box.
Decode the last axis first. Mark entire bad lines independently of which
coordinate is requested. The one-line checks come from the pinned Decode.lean.
-/
namespace SharingCheck
open Finset SharedAmplification

abbrev Flags := Bool → Prop

/-- False means that even correct replies may be missing. -/
def Valid (full : Prop) (x : Bool) (r : Flags) : Prop :=
  (∀ v, r v → x = v) ∧ (full → r x)

structure Codec (A I : Type) where
  send : (A → Bool) → I → Bool
  read : (I → Flags) → A → Flags

variable {A I B J : Type}

def Safe (c : Codec A I) (budget : ℕ) : Prop :=
  ∀ (full : Prop) (m : A → Bool) (r : I → Flags) (bad : Finset I),
    bad.card < budget →
    (∀ i, i ∉ bad → Valid full (c.send m i) (r i)) →
    ∀ a, Valid full (m a) (c.read r a)

def line [Fintype I] (enc : (A → Bool) → I → Bool) (b : ℕ) : Codec A I where
  send := enc
  read r a v := ∃ m, passes univ b r enc m ∧ m a = v

theorem lineSafe [Fintype I] (enc : (A → Bool) → I → Bool) (b : ℕ)
    (len : (univ : Finset I).card = 16*b)
    (distance : ∀ x y, x ≠ y → ∃ d : Finset I, 2*b ≤ d.card ∧
      ∀ i ∈ d, enc x i ≠ enc y i) :
    Safe (line enc b) b := by
  intro full m r bad few ok a
  constructor
  · rintro v ⟨x, vote, val⟩
    have eq : x = m := by
      refine sound len few ?_ (fun i _ hi => (ok i hi).1) vote
      intro y hy
      obtain ⟨d, size, ne⟩ := distance y m hy
      exact ⟨d, subset_univ _, size, ne⟩
    exact eq ▸ val
  · intro exactAt
    exact ⟨m, complete len few (fun i _ hi => (ok i hi).2 exactAt), rfl⟩

def tensor (c : Codec A I) (d : Codec B J) : Codec (A × B) (I × J) where
  send m ij := d.send (fun b => c.send (fun a => m (a,b)) ij.1) ij.2
  read r ab := c.read (fun i => d.read (fun j => r (i,j)) ab.2) ab.1

theorem tensorSafe {c : Codec A I} {d : Codec B J} {s b : ℕ}
    (prior : Safe c s) (last : Safe d b) (pos : 0 < b) :
    Safe (tensor c d) (s*b) := by
  classical
  intro full m r bad few ok ab
  let row := fun i : I => bad.filter (fun ij => ij.1 = i)
  let hot := (bad.image Prod.fst).filter (fun i => b ≤ (row i).card)
  have total : bad.card = ∑ i ∈ bad.image Prod.fst, (row i).card :=
    card_eq_sum_card_fiberwise (f := Prod.fst) (fun _ h => mem_image_of_mem _ h)
  have fh : hot.card < s := by
    have lower : ∑ _i ∈ hot, b ≤ ∑ i ∈ hot, (row i).card :=
      sum_le_sum (fun _ hi => (mem_filter.mp hi).2)
    rw [sum_const] at lower
    change hot.card * b ≤ ∑ i ∈ hot, (row i).card at lower
    have upper : ∑ i ∈ hot, (row i).card ≤ bad.card := by
      rw [total]
      exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => Nat.zero_le _)
    exact Nat.lt_of_mul_lt_mul_right (lt_of_le_of_lt (le_trans lower upper) few)
  refine prior full (fun a => m (a, ab.2))
    (fun i => d.read (fun j => r (i,j)) ab.2) hot fh ?_ ab.1
  intro i good
  have small : (row i).card < b := by
    apply lt_of_not_ge
    intro big
    obtain ⟨ij, hi⟩ := card_pos.mp (lt_of_lt_of_le pos big)
    obtain ⟨mem, eq⟩ := mem_filter.mp hi
    exact good (mem_filter.mpr ⟨mem_image.mpr ⟨ij, mem, eq⟩, big⟩)
  refine last full (fun a => c.send (fun x => m (x,a)) i)
    (fun j => r (i,j)) ((row i).image Prod.snd) (lt_of_le_of_lt card_image_le small) ?_ ab.2
  intro j hj
  exact ok (i,j) (fun h => hj (mem_image.mpr ⟨(i,j), mem_filter.mpr ⟨h,rfl⟩, rfl⟩))

def Box (A : Type) : ℕ → Type
  | 0 => Unit
  | h+1 => Box A h × A

def power (c : Codec A I) : (h : ℕ) → Codec (Box A h) (Box I h)
  | 0 => ⟨fun m _ => m (), fun r _ => r ()⟩
  | h+1 => tensor (power c h) c

theorem powerSafe {c : Codec A I} {b : ℕ} (pos : 0 < b)
    (base : Safe c b) (h : ℕ) : Safe (power c h) (b^h) := by
  induction h with
  | zero =>
    intro full m r bad few ok a
    rw [pow_zero] at few
    have empty := card_eq_zero.mp (Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ few))
    change Unit at a
    cases a
    exact ok () (by simp [empty])
  | succ h ih =>
    rw [pow_succ]
    exact tensorSafe ih base pos

#print axioms lineSafe
#print axioms tensorSafe
#print axioms powerSafe
end SharingCheck
