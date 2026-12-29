import Std

namespace LinearUses.Clock

-- The charged clock positions are 1,...,J.
def running (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | i+1 => running f i + f (i+1)

def via (d prev : Nat) := max d ((prev + 1)/2)
def size (l r : Nat → Nat) (i : Nat) := max (l i) (r i)

def Scans (J : Nat) (d l r : Nat → Nat) :=
  l 0 = 0 ∧ r (J+1) = 0 ∧
  ∀ i, 1 ≤ i → i ≤ J →
    l i = via (d i) (l (i-1)) ∧ r i = via (d i) (r (i+1))

variable {J : Nat} {d l r : Nat → Nat}

theorem demand (h : Scans J d l r) (i : Nat) (hi : 1 ≤ i) (hj : i ≤ J) :
    d i ≤ size l r i := by
  have ⟨a,b⟩ := h.2.2 i hi hj
  unfold via at a b
  unfold size
  omega

theorem neighbours (h : Scans J d l r) (i : Nat) (hi : 1 ≤ i) (hj : i < J) :
    size l r i ≤ 2 * size l r (i+1) ∧ size l r (i+1) ≤ 2 * size l r i := by
  have ⟨a,b⟩ := h.2.2 i hi (by omega)
  have ⟨c,e⟩ := h.2.2 (i+1) (by omega) (by omega)
  simp only [Nat.add_sub_cancel,via] at a b c e
  unfold size
  omega

theorem cost (h : Scans J d l r) (W : Nat) (hd : running d J ≤ 3*W) (hj : J ≤ W) :
    running (size l r) J ≤ 14*W := by
  have inv (k : Nat) (hk : k ≤ J) :
      running (size l r) k ≤ running l k + running r k ∧
      running l k + l k ≤ 2 * running d k + k ∧
      running r k + r 1 ≤ 2 * running d k + k + r (k+1) := by
    induction k with
    | zero => simp [running,h.1]
    | succ k ih =>
      have old := ih (by omega)
      have ⟨a,b⟩ := h.2.2 (k+1) (by omega) hk
      simp only [Nat.add_sub_cancel, via] at a b
      simp only [running]
      have cap : size l r (k+1) ≤ l (k+1) + r (k+1) := by unfold size; omega
      omega
  have bounds := inv J (by omega)
  have right := h.2.1
  omega

-- Clock position s carries the prefix of s ones, positions 0,...,J.
def bit (s i : Nat) : Bool := decide (i ≤ s)
def next (J s : Nat) := if s = J then 0 else s+1
def prev (J s : Nat) := if s = 0 then J else s-1

theorem shifts (s i : Nat) (hs : s ≤ J) (hi : 1 ≤ i) (hj : i ≤ J) :
    bit (next J s) i = (bit s (i-1) && !bit s J) ∧
    bit (prev J s) i = (bit s (i+1) || !bit s 1) := by
  constructor <;> rw [Bool.eq_iff_iff] <;> simp [next,prev,bit] <;> split <;> omega

theorem parse (a : Nat → Bool) (h0 : a 0 = true)
    (h : ∀ i, 1 ≤ i → i ≤ J → a i = true → a (i-1) = true) :
    ∃ s, s ≤ J ∧ ∀ i, i ≤ J → a i = bit s i := by
  induction J with
  | zero =>
    refine ⟨0, Nat.le_refl _, ?_⟩
    intro i hi
    have : i = 0 := by omega
    subst i
    exact h0
  | succ j ih =>
    obtain ⟨s,hs,eq⟩ := ih (fun i lo up => h i lo (by omega))
    cases hn : a (j+1) with
    | false =>
      refine ⟨s, by omega, ?_⟩
      intro i up
      by_cases k : i ≤ j
      · exact eq i k
      · have : i = j+1 := by omega
        subst i
        simp [hn,bit] <;> omega
    | true =>
      have e := h (j+1) (by omega) (by omega) hn
      simp only [Nat.add_sub_cancel, eq j (by omega), bit, decide_eq_true_eq] at e
      refine ⟨j+1, by omega, ?_⟩
      intro i up
      by_cases k : i ≤ j
      · rw [eq i k]
        simp [bit,up,show i ≤ s by omega]
      · have : i = j+1 := by omega
        subst i
        simp [bit,hn]

#print axioms demand
#print axioms neighbours
#print axioms cost
#print axioms shifts
#print axioms parse
end LinearUses.Clock
