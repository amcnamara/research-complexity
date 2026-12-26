import Std

namespace Region
def bin : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, j + 1 => bin n (j + 1) + bin n j

inductive Probe (I Z : Type) where
  | done (z : Z)
  | ask (i : I) (a b : Probe I Z)

variable {I Z : Type}
open Probe

def fits : Probe I Z → Nat → Prop
  | done _, _ => True
  | ask _ _ _, 0 => False
  | ask _ a b, n + 1 => fits a n ∧ fits b n

/-- Terminal records with exactly j positive replies. Each record contains
    the output and the positive names in chronological order. -/
def records : Probe I Z → Nat → List (Z × List I)
  | done z, 0 => [(z,[])]
  | done _, _+1 => []
  | ask _ a _, 0 => records a 0
  | ask i a b, j+1 =>
      records a (j+1) ++ (records b j).map (fun x => (x.1,i::x.2))

/-- Possible lists of the first j positive names. -/
def starts : Probe I Z → Nat → List (List I)
  | _, 0 => [[]]
  | done _, _+1 => []
  | ask i a b, j+1 => starts a (j+1) ++ (starts b j).map (i :: ·)

def run (x : I → Bool) : Probe I Z → Z × List I
  | done z => (z,[])
  | ask i a b => if x i then ((run x b).1,i::(run x b).2) else run x a

theorem count {p : Probe I Z} {n : Nat} (h : fits p n) (j : Nat) :
    (records p j).length ≤ bin n j ∧ (starts p j).length ≤ bin n j := by
  induction p generalizing n j with
  | done z =>
    cases j <;> simp [records, starts, bin]
  | ask i a b ia ib =>
    cases n with
    | zero => contradiction
    | succ n =>
      cases j with
      | zero =>
        have le := (ia h.1 0).1
        simpa [records, starts, bin] using le
      | succ j =>
        simp only [records, starts, List.length_append, List.length_map, bin]
        have la := ia h.1 (j+1)
        have lb := ib h.2 j
        exact ⟨Nat.add_le_add la.1 lb.1, Nat.add_le_add la.2 lb.2⟩

theorem covered (x : I → Bool) (p : Probe I Z) :
    run x p ∈ records p (run x p).2.length := by
  induction p with
  | done z => simp [run,records]
  | ask i a b ia ib =>
    cases e : x i
    · simp only [run,e,Bool.false_eq_true,if_false]
      generalize (run x a).2.length = j at *
      cases j
      · exact ia
      · exact List.mem_append_left _ ia
    · simp only [run,e,if_true,List.length_cons,records]
      exact List.mem_append_right _ (List.mem_map.mpr ⟨run x b,ib,rfl⟩)

theorem first (x : I → Bool) (p : Probe I Z) (j : Nat) (h : j ≤ (run x p).2.length) :
    (run x p).2.take j ∈ starts p j := by
  induction p generalizing j with
  | done z =>
    have : j = 0 := Nat.eq_zero_of_le_zero h
    simp [this,starts]
  | ask i a b ia ib =>
    cases j with
    | zero => simp [starts]
    | succ j =>
      cases e : x i
      · simp only [run,e,Bool.false_eq_true,if_false] at h ⊢
        exact List.mem_append_left _ (ia _ h)
      · simp only [run,e,if_true,List.length_cons,List.take_succ_cons] at h ⊢
        exact List.mem_append_right _ (List.mem_map.mpr ⟨_,ib j (by omega),rfl⟩)

#print axioms count
#print axioms covered
#print axioms first
end Region
