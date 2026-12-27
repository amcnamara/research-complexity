import Std

/- The work head positions are integers. Edge e joins e-1 and e.
   Endpoints may repeat while the head holds. -/
namespace Paid

/-- A changed site outside the region between extreme low edges
    must already be paid, with at most two exceptions. -/
theorem fringe (low : Int → Prop) (a b i j p : Int)
    (site : a ≤ p ∧ p < b)
    (encloses : ∀ e, a ≤ e → e ≤ b → low e → i ≤ e ∧ e ≤ j)
    (unpaid : low p ∨ low (p+1))
    (outside : ¬ (i ≤ p ∧ p < j)) :
    p = i-1 ∨ p = j := by
  rcases unpaid with l | r
  · have := encloses p site.1 (by omega) l
    omega
  · have := encloses (p+1) (by omega) (by omega) r
    omega

def count (weight : Int → Int → Nat) (x : Int) : List Int → Nat
  | [] => 0
  | y :: ys => weight x y + count weight y ys

def onCell (p x : Int) : Nat := if x = p then 1 else 0
def edge (e x y : Int) : Nat :=
  if (x = e-1 ∧ y = e) ∨ (x = e ∧ y = e-1) then 1 else 0
def leave (p x y : Int) : Nat :=
  if x = p ∧ y ≠ x then 1 else 0
def move (x y : Int) : Nat := if y ≠ x then 1 else 0

private theorem one (p x y : Int) :
    edge p x y + edge (p+1) x y + onCell p x ≤ 2 * leave p x y + onCell p y := by
  unfold edge onCell leave
  repeat' first | omega | split

private theorem flow (p x : Int) (ys : List Int) :
    count (edge p) x ys + count (edge (p+1)) x ys + onCell p x ≤
      2 * count (leave p) x ys + 1 := by
  induction ys generalizing x with
  | nil => simp [count, onCell]; split <;> omega
  | cons y ys ih =>
    simp only [count]
    have := one p x y
    specialize ih y
    omega

/-- Two high edges imply enough actual departures even for a
    trajectory truncated on arrival at the paid site. -/
theorem departures (p x : Int) (ys : List Int) (u : Nat)
    (left : u ≤ count (edge p) x ys)
    (right : u ≤ count (edge (p+1)) x ys) :
    u ≤ count (leave p) x ys := by
  have := flow p x ys
  omega

def total (sites : List Int) (x : Int) (ys : List Int) : Nat :=
  (sites.map (fun p => count (leave p) x ys)).sum

private theorem singleMove (sites : List Int) (x y : Int) (nodup : sites.Nodup) :
    (sites.map (fun p => leave p x y)).sum ≤ move x y := by
  by_cases step : y ≠ x
  · have formula : (sites.map (fun p => leave p x y)).sum =
        if x ∈ sites then 1 else 0 := by
      induction sites with
      | nil => simp
      | cons p ps ih =>
        obtain ⟨fresh, rest⟩ := List.nodup_cons.mp nodup
        simp only [List.map_cons, List.sum_cons, List.mem_cons, ih rest]
        by_cases eq : x = p
        · subst p
          simp [leave, step, fresh]
        · simp [leave, eq]
    rw [formula]
    simp only [move, if_pos step]
    split <;> omega
  · have zero : ∀ p : Int, leave p x y = 0 := by
      intro p
      unfold leave
      split <;> omega
    induction sites with
    | nil => simp
    | cons p ps ih =>
      simp only [List.map_cons, List.sum_cons, zero p, Nat.zero_add]
      exact ih (List.nodup_cons.mp nodup).2

private theorem separate (sites : List Int) (x : Int) (ys : List Int) (nodup : sites.Nodup) :
    total sites x ys ≤ count move x ys := by
  induction ys generalizing x with
  | nil =>
    induction sites with
    | nil => simp [total]
    | cons p ps ih =>
      simpa [total, count] using ih (List.nodup_cons.mp nodup).2
  | cons y zs ih =>
    have next : total sites x (y :: zs) =
        (sites.map (fun p => leave p x y)).sum + total sites y zs := by
      clear ih nodup
      induction sites with
      | nil => simp [total]
      | cons p ps hs =>
        unfold total at *
        simp only [count] at hs
        simp only [List.map_cons, List.sum_cons, count]
        omega
    rw [next, count]
    exact Nat.add_le_add (singleMove sites x y nodup) (ih y)

/-- This theorem charges actual movement in a single observed walk.
    No repeated use of an edge at different thresholds is summed. -/
theorem bill (sites : List Int) (x : Int) (ys : List Int) (u : Nat)
    (nodup : sites.Nodup)
    (high : ∀ p ∈ sites, u ≤ count (edge p) x ys ∧ u ≤ count (edge (p+1)) x ys) :
    sites.length * u ≤ count move x ys := by
  refine Nat.le_trans ?_ (separate sites x ys nodup)
  clear nodup
  induction sites with
  | nil => simp [total]
  | cons p ps ih =>
    have h := high p (List.mem_cons_self ..)
    have due := departures p x ys u h.1 h.2
    have rest := ih (fun q hq => high q (List.mem_cons_of_mem p hq))
    unfold total at *
    simp only [List.length_cons, Nat.succ_mul, List.map_cons, List.sum_cons]
    omega

#print axioms fringe
#print axioms departures
#print axioms bill
end Paid
