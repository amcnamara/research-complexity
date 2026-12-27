import Std

namespace PinBands

/- For a fixed itinerary of visits the public ports include entry, exit,
   input cursors and state. Private actions can include the actual bits,
   transition lists and the number of work moves in each phase. -/
variable {I P E S : Type}
variable [DecidableEq I]

def update (h : I → S) (i : I) (x : S) (j : I) := if j = i then x else h j

inductive Walk (step : I → P → S → E → S → Prop) :
    List (I × P) → (I → S) → List E → (I → S) → Prop
  | stop (h : I → S) : Walk step [] h [] h
  | go {i p h e x ps es z} : step i p (h i) e x →
      Walk step ps (update h i x) es z →
      Walk step ((i,p)::ps) h (e::es) z

def selected (i : I) : List (I × P) → List E → List (P × E)
  | (j,p)::ps, e::es =>
      if i = j then (p,e)::selected i ps es else selected i ps es
  | _, _ => []

theorem combine {step : I → P → S → E → S → Prop} {ps : List (I × P)}
    {h z : I → I → S} {es : I → List E}
    (paths : ∀ i, Walk step ps (h i) (es i) (z i)) :
    ∃ xs, Walk step ps (fun i => h i i) xs (fun i => z i i) ∧
          ∀ i, selected i ps xs = selected i ps (es i) := by
  induction ps generalizing h es with
  | nil =>
    have diag : (fun i => h i i) = (fun i => z i i) := by
      funext i
      have hz : ∀ {x y events}, Walk step [] x events y → x = y := by
        intro x y events a
        cases a
        rfl
      exact congrFun (hz (paths i)) i
    exact ⟨[], diag ▸ .stop _, by intro i; simp [selected]⟩
  | cons head ps ih =>
    obtain ⟨j, p⟩ := head
    have split : ∀ i, ∃ e x tail, es i = e :: tail ∧ step j p (h i j) e x ∧
        Walk step ps (update (h i) j x) tail (z i) := by
      have first : ∀ {a b ev}, Walk step ((j,p)::ps) a ev b →
          ∃ e x tail, ev = e::tail ∧ step j p (a j) e x ∧
            Walk step ps (update a j x) tail b := by
        intro a b ev path
        cases path with
        | go one rest => exact ⟨_, _, _, rfl, one, rest⟩
      exact fun i => first (paths i)
    let e := fun i => Classical.choose (split i)
    have rest := fun i => Classical.choose_spec (split i)
    let x := fun i => Classical.choose (rest i)
    have endPart := fun i => Classical.choose_spec (rest i)
    let tail := fun i => Classical.choose (endPart i)
    have reach : ∀ i, es i = e i :: tail i ∧ step j p (h i j) (e i) (x i) ∧
        Walk step ps (update (h i) j (x i)) (tail i) (z i) :=
      fun i => Classical.choose_spec (endPart i)
    obtain ⟨ys, run, seen⟩ := ih (h := fun i => update (h i) j (x i))
      (es := tail) (fun i => (reach i).2.2)
    have eq : (fun i => update (h i) j (x i) i) =
        update (fun i => h i i) j (x j) := by
      funext i
      by_cases hj : i = j <;> simp [update, hj]
    rw [eq] at run
    refine ⟨e j :: ys, .go (reach j).2.1 run, ?_⟩
    intro i
    rw [(reach i).1]
    by_cases hij : i = j
    · subst i; simp [selected, seen]
    · simp [selected, hij, seen]

/-- Greedily completing bands of mass at least 4/1024 leaves < 4/1024.
    Each full band weighs at most 5/1024. -/
theorem enough (m mass full : Nat) (positive : 0 < m)
    (light : 5*m ≤ 6*mass)
    (cover : 1024*mass ≤ 5*m*full + 4*m) : 160 ≤ full := by
  by_cases small : 160 ≤ full
  · exact small
  have := Nat.mul_le_mul_left (5*m) (show full ≤ 159 by omega)
  omega

#print axioms combine
#print axioms enough
end PinBands
