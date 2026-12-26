import Std

/-!
Each row describes a fixed directed graph on one input pair.
Vertices are listed as star :: others. Matrix entries count edges,
including possible loops. We do not assume the star has indegree zero.
-/
namespace Endpoint

variable {V : Type} (A : V → V → Int)

def incoming (vs : List V) (v : V) : Int := (vs.map (fun u => A u v)).sum
def outgoing (vs : List V) (u : V) : Int := (vs.map (A u)).sum

private theorem splitSum (f g : V → Int) (us : List V) :
    (us.map fun u => f u + g u).sum = (us.map f).sum + (us.map g).sum := by
  induction us with
  | nil => simp
  | cons u us ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega

theorem balance (us vs : List V) :
    (us.map (outgoing A vs)).sum = (vs.map (incoming A us)).sum := by
  induction us with
  | nil =>
    induction vs with
    | nil => simp
    | cons v vs ih =>
      simp only [List.map_cons, List.sum_cons, List.map_nil, List.sum_nil] at ih ⊢
      have hz : incoming A [] v = 0 := by simp [incoming]
      omega
  | cons u us ih =>
    have hs : incoming A (u :: us) = fun v => A u v + incoming A us v := by
      funext v
      simp [incoming]
    rw [hs, splitSum, List.map_cons, List.sum_cons, ih]
    rfl

def charge (root : Bool) (i o : Int) : Int :=
  (if root then 1 else 0) + i - o

def allowed (root : Bool) (i o : Int) : Prop :=
  o = 0 ∨ (if root then i ≠ 0 else i = 0)

theorem supported (root : Bool) (i o : Int) (hi : 0 ≤ i ∧ i ≤ 1)
    (ho : 0 ≤ o ∧ o ≤ 1) (hne : charge root i o ≠ 0) :
    allowed root i o := by
  cases root <;> simp [charge, allowed] at * <;> omega

theorem total (star : V) (rest : List V) :
    let s := star :: rest
    charge true (incoming A s star) (outgoing A s star) +
      (rest.map fun v => charge false (incoming A s v) (outgoing A s v)).sum = 1 := by
  let vs := star :: rest
  have h := balance A vs vs
  change outgoing A vs star + (rest.map (outgoing A vs)).sum =
    incoming A vs star + (rest.map (incoming A vs)).sum at h
  have hd : (rest.map fun v => charge false (incoming A vs v) (outgoing A vs v)).sum
      + (rest.map (outgoing A vs)).sum = (rest.map (incoming A vs)).sum := by
    rw [← splitSum]
    simp [charge]
  change charge true (incoming A vs star) (outgoing A vs star) +
    (rest.map fun v => charge false (incoming A vs v) (outgoing A vs v)).sum = 1
  rw [show charge true (incoming A vs star) (outgoing A vs star) =
    1 + incoming A vs star - outgoing A vs star by rfl]
  omega

#print axioms Endpoint.balance
#print axioms Endpoint.supported
#print axioms Endpoint.total

end Endpoint
