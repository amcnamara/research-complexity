import Std

/-!
One polarity of the forest. E u v means that eligible gate u reads wire v.
Roots exclude input wires. Each component path stops before other roots.
-/
namespace ForestCount

variable {A : Type} {E : A → A → Prop} {root : A → Prop}

inductive Member (E : A → A → Prop) (root : A → Prop) (r : A) : A → Prop where
  | start : root r → Member E root r r
  | edge {u v} : Member E root r u → E u v → ¬root v → Member E root r v

/-- If eligible readers are unique per wire, so is the first root. -/
theorem unique {r s v : A} (reader : ∀ u u' x, E u x → E u' x → u = u')
    (p : Member E root r v) (q : Member E root s v) : r = s := by
  induction p generalizing s with
  | start h =>
    cases q with
    | start => rfl
    | edge _ _ no => exact (no h).elim
  | edge _ e no ih =>
    cases q with
    | start h => exact (no h).elim
    | edge q' e' _ =>
      have eq := reader _ _ _ e e'
      cases eq
      exact ih q'

private theorem appendDistinct {l k : List A} (hl : l.Nodup) (hk : k.Nodup)
    (disjoint : ∀ a ∈ l, a ∉ k) : (l ++ k).Nodup := by
  induction l with
  | nil => exact hk
  | cons x xs ih =>
    obtain ⟨fresh, hxs⟩ := List.nodup_cons.mp hl
    refine List.nodup_cons.mpr ⟨?_, ih hxs (fun a ha => disjoint a (by simp [ha]))⟩
    simp [fresh, disjoint x (by simp)]

private theorem compareLengths [DecidableEq A] {l k : List A}
    (hl : l.Nodup) (sub : l ⊆ k) : l.length ≤ k.length := by
  induction l generalizing k with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨fresh, hxs⟩ := List.nodup_cons.mp hl
    have xk := sub (by simp : x ∈ x :: xs)
    have pos : 0 < k.length := List.length_pos_of_mem xk
    have sub' : xs ⊆ k.erase x := by
      intro a ha
      have ne : a ≠ x := fun e => fresh (e ▸ ha)
      exact (List.mem_erase_of_ne ne).mpr (sub (by simp [ha]))
    have h := ih hxs sub'
    rw [List.length_erase_of_mem xk] at h
    rw [List.length_cons]
    omega

/-- Use one list of distinct roots per polarity and one list of distinct raw
inputs per root. No disjointness assumption on these input sets is needed. -/
theorem incidence [DecidableEq A] (reader : ∀ u u' x, E u x → E u' x → u = u')
    (raw R : List A) (U : A → List A) (hr : R.Nodup)
    (valid : ∀ r ∈ R, (U r).Nodup ∧ ∀ x ∈ U r, x ∈ raw ∧ Member E root r x) :
    (R.map fun r => (U r).length).sum ≤ raw.length := by
  rw [← List.length_flatMap]
  have sub : R.flatMap U ⊆ raw := by
    intro x hx
    obtain ⟨r, hr', h⟩ := List.mem_flatMap.mp hx
    exact ((valid r hr').2 x h).1
  refine compareLengths ?_ sub
  clear sub
  induction R with
  | nil => simp
  | cons r rs ih =>
    obtain ⟨fresh, hrs⟩ := List.nodup_cons.mp hr
    have v := valid r (by simp)
    rw [List.flatMap_cons]
    refine appendDistinct v.1 (ih hrs (fun s hs => valid s (by simp [hs]))) ?_
    intro x hx bad
    obtain ⟨s, hs, h⟩ := List.mem_flatMap.mp bad
    have eq := unique reader (v.2 x hx).2 ((valid s (by simp [hs])).2 x h).2
    exact fresh (eq.symm ▸ hs)

/-- Extra pin cost beyond one pin per root, summed over the batch. -/
def extra (R : List A) (U : A → List A) (miss : A → Nat) :=
  (R.map fun r => ((U r).length - 1) * miss r).sum

private theorem charge (R : List A) (U : A → List A) (miss : A → Nat) (cap : Nat)
    (pair : ∀ r ∈ R, 2 ≤ (U r).length → miss r ≤ cap) :
    extra R U miss ≤ (R.map fun r => (U r).length).sum * cap := by
  induction R with
  | nil => simp [extra]
  | cons r rs ih =>
    have step : ((U r).length - 1) * miss r ≤ (U r).length * cap := by
      by_cases h : 2 ≤ (U r).length
      · exact Nat.mul_le_mul (Nat.sub_le _ _) (pair r (by simp) h)
      · have eq : (U r).length - 1 = 0 := by omega
        simp [eq]
    have tail := ih (fun s hs => pair s (by simp [hs]))
    simp only [extra, List.map_cons, List.sum_cons, Nat.add_mul] at *
    exact Nat.add_le_add step tail

theorem oneSide [DecidableEq A] (reader : ∀ u u' x, E u x → E u' x → u = u')
    (raw R : List A) (U : A → List A) (hr : R.Nodup)
    (valid : ∀ r ∈ R, (U r).Nodup ∧ ∀ x ∈ U r, x ∈ raw ∧ Member E root r x)
    (miss : A → Nat) (cap : Nat)
    (pair : ∀ r ∈ R, 2 ≤ (U r).length → miss r ≤ cap) :
    extra R U miss ≤ raw.length * cap :=
  Nat.le_trans (charge R U miss cap pair)
    (Nat.mul_le_mul_right cap (incidence reader raw R U hr valid))

#print axioms oneSide

/-- Sum over 4*h*q probes. S is |J|+R. The pin inequality counts at least
N-B pins per probe. The two side bounds are the outputs of oneSide for
cap ≤ (2*h-1)*q, the worst-case number of monochromatic misses. -/
theorem combine {N B S g δ h q cap x y : Nat} (pos : 0 < q)
    (deficit : δ + 2*N ≤ g + 1 + 2*B) (boundary : S ≤ 6*B + 84*δ)
    (balance : cap + q ≤ 2*h*q)
    (pins : 4*h*q*N ≤ 4*h*q*(B+S) + x + y)
    (left : x ≤ N * cap) (right : y ≤ N * cap) :
    (336*h+1)*N ≤ 168*h*(g+1) + 350*h*B := by
  have a := Nat.mul_le_mul_left N balance
  have b : 2*q*N ≤ 4*h*q*(B+S) := by
    rw [Nat.mul_add, Nat.mul_comm N (2*h*q)] at a
    rw [show 4*h*q*N = 2*(2*h*q*N) by
      rw [← Nat.mul_assoc, ← Nat.mul_assoc, ← Nat.mul_assoc]] at pins
    rw [Nat.mul_assoc, Nat.mul_comm q N]
    omega
  have c : N ≤ 2*h*(B+S) := by
    apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos (by decide : 0 < 2) pos)
    exact Nat.le_trans b (Nat.le_of_eq (by
      change 2*2*h*q*(B+S) = 2*q*(2*h*(B+S))
      ac_rfl))
  have d := Nat.mul_le_mul_left h boundary
  have e := Nat.mul_le_mul_left h deficit
  rw [Nat.mul_add, Nat.mul_left_comm h 6, Nat.mul_left_comm h 84] at d
  rw [Nat.mul_add, Nat.mul_add h (g + 1), Nat.mul_left_comm h 2,
    Nat.mul_left_comm h 2] at e
  rw [Nat.mul_assoc, Nat.mul_add] at c
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc, Nat.mul_assoc 168,
    Nat.mul_assoc 350]
  omega

#print axioms combine

/-- Number of failures on one base table and its complement, for a
fixed polarity. For nonempty U exactly one offset fails iff U is constant. -/
def loss (U : List A) (f : A → Bool) : Nat :=
  (if U.all f then 1 else 0) + (if U.all (fun a => !(f a)) then 1 else 0)

private theorem lossPair (x y : A) (xs : List A) (f : A → Bool) :
    loss (x :: y :: xs) f + (if f x != f y then 1 else 0) ≤ 1 := by
  cases hx : f x <;> cases hy : f y <;>
    simp [loss, hx, hy] <;> split <;> omega

theorem missBound (U raw : List A) (F : List (A → Bool)) (h q : Nat)
    (batch : F.length = 2*h*q)
    (sep : ∀ x ∈ raw, ∀ y ∈ raw, x ≠ y → q ≤ (F.filter fun f => f x != f y).length)
    (sub : U ⊆ raw) (distinct : U.Nodup) (size : 2 ≤ U.length) :
    (F.map (loss U)).sum + q ≤ 2*h*q := by
  match U with
  | [] | [_] => simp at size
  | x :: y :: xs =>
    have ne : x ≠ y := fun e => (List.nodup_cons.mp distinct).1 (by simp [e])
    have lower := sep x (sub (by simp)) y (sub (by simp)) ne
    rw [← batch]
    apply Nat.le_trans (Nat.add_le_add_left lower _)
    clear lower batch sep
    induction F with
    | nil => simp
    | cons f fs ih =>
      have step := lossPair x y xs f
      rw [List.map_cons, List.sum_cons, List.filter_cons, List.length_cons]
      split <;> rename_i e
      · simp [e] at step ⊢
        omega
      · simp [e] at step ⊢
        omega

#print axioms missBound

structure Side (raw : List A) where
  reads : A → A → Prop
  root : A → Prop
  R : List A
  U : A → List A
  reader : ∀ u u' x, reads u x → reads u' x → u = u'
  distinct : R.Nodup
  valid : ∀ r ∈ R, (U r).Nodup ∧ ∀ x ∈ U r, x ∈ raw ∧ Member reads root r x

variable {raw : List A}

def Side.total (side : Side raw) (F : List (A → Bool)) :=
  extra side.R side.U (fun r => (F.map (loss (side.U r))).sum)

/-- The forest interface, the separation of the base tables, and the sum
of the pin inequalities suffice for the claimed finite lower bound. -/
theorem lower [DecidableEq A] {N B J g δ h q : Nat} (nraw : raw.length = N) (hh : 0 < h)
    (L R : Side raw) (F : List (A → Bool)) (pos : 0 < q)
    (batch : F.length = 2*h*q)
    (sep : ∀ x ∈ raw, ∀ y ∈ raw, x ≠ y → q ≤ (F.filter fun f => f x != f y).length)
    (deficit : δ + 2*N ≤ g + 1 + 2*B)
    (boundary : J + L.R.length + R.R.length ≤ 6*B + 84*δ)
    (pins : 4*h*q*N ≤ 4*h*q*(B + (J + L.R.length + R.R.length)) + L.total F + R.total F) :
    (336*h+1)*N ≤ 168*h*(g+1) + 350*h*B := by
  have side (v : Side raw) : v.total F ≤ N * (2*h*q - q) := by
    rw [← nraw]
    refine oneSide v.reader _ v.R v.U v.distinct v.valid _ _ ?_
    intro r hr size
    obtain ⟨nd, vp⟩ := v.valid r hr
    have sub : v.U r ⊆ raw := fun {_} hx => (vp _ hx).1
    have a := missBound (v.U r) raw F h q batch sep sub nd size
    dsimp
    omega
  have hq : q ≤ 2*h*q := by
    simpa using Nat.mul_le_mul_right q (show 1 ≤ 2*h by omega)
  exact combine pos deficit boundary (Nat.le_of_eq (Nat.sub_add_cancel hq)) pins (side L) (side R)

#print axioms lower
end ForestCount
