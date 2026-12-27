import Average

/-! The first missed mixed difference of the simplex in (10).
Build Average.olean from the pinned bt-bands source as in return.md. -/
namespace Boundary
open BandAverage

def corner : List Nat → (List Nat → Bool) → Bool
  | [], f => f []
  | w :: ws, f =>
      corner ws (fun xs => f (w :: xs) ^^ f ((w-1) :: xs))

theorem trim (f : Nat → Bool) (w b : Nat) (h : w ≤ b)
    (vanish : ∀ i, w ≤ i → f i = false) :
    addFirst f b = addFirst f w := by
  induction b with
  | zero => rw [show w = 0 by omega]
  | succ b ih =>
    by_cases hb : w ≤ b
    · simp [addFirst, ih hb, vanish b hb]
    · rw [show w = b+1 by omega]

theorem firstMiss (ws : List Nat) (b : Nat) (f : List Nat → Bool)
    (st : stable ws f) (hp : ∀ w ∈ ws, 0 < w) (cost : ws.sum = b+1) :
    simplex ws.length b f = (f ws ^^ corner ws f) := by
  induction ws generalizing f b with
  | nil => simp at cost
  | cons w ws ih =>
    rw [stable] at st
    rw [List.sum_cons] at cost
    obtain ⟨hw, hs⟩ := List.forall_mem_cons.mp hp
    cases w with
    | zero => omega
    | succ u =>
      rw [List.length_cons, simplex, corner]
      let values := fun i => f (i :: ws)
      by_cases emp : ws = []
      · subst ws
        simp only [List.sum_nil] at cost
        have eq : b = u := by omega
        subst b
        change addFirst (fun i => values (i+1) ^^ values i) u = _
        rw [telescope]
        simp [values, st.1, corner]
      · have positive : ws.sum > 0 := by
          cases ws with
          | nil => contradiction
          | cons x xs =>
            have := hs x (by simp)
            rw [List.sum_cons]
            omega
        let D := fun i xs => f ((i+1) :: xs) ^^ f (i :: xs)
        let F := fun i => simplex ws.length (b-(i+1)) (D i)
        have vanish (i : Nat) (hi : u+1 ≤ i) : F i = false := by
          have zero : D i = (fun _ => false) := by
            funext xs
            simp [D, st.2.1 i hi]
          simp [F, zero, simplexZero]
        have below : addFirst F u = addFirst (fun i => values (i+1) ^^ values i) u := by
          apply congrFirst
          intro i hi
          exact recover ws (b-(i+1)) _ (combine ws _ _ (st.2.2 (i+1)) (st.2.2 i))
            (by omega)
        have last : F u = (D u ws ^^ corner ws (D u)) :=
          ih _ _ (combine ws _ _ (st.2.2 (u+1)) (st.2.2 u)) hs (by omega)
        change addFirst F b = _
        rw [trim F (u+1) b (by omega) vanish, addFirst, below, telescope, last]
        simp [values, D, st.1, Bool.xor_assoc, Bool.xor_left_comm]

/-- Product of local factors as in (17). -/
def value (e : Nat → Nat → Bool) : List Nat → List Nat → Bool
  | [], _ => true
  | _ :: _, [] => false
  | w :: ws, i :: xs => e w i && value e ws xs

theorem vanishes (e : Nat → Nat → Bool)
    (zero : ∀ w, 0 < w → e w 0 = false)
    (above : ∀ w i, 0 < w → w ≤ i → e w i = true)
    (before : ∀ w, 0 < w → e w (w-1) = false)
    (ws : List Nat) (b : Nat) (hp : ∀ w ∈ ws, 0 < w) (cost : ws.sum = b+1) :
    simplex ws.length b (value e ws) = false := by
  have aux : stable ws (value e ws) ∧ value e ws ws = true ∧
      corner ws (value e ws) = true := by
    clear cost
    induction ws with
    | nil => simp [stable, value, corner]
    | cons w ws ih =>
      obtain ⟨hw, hs⟩ := List.forall_mem_cons.mp hp
      obtain ⟨st, eval, top⟩ := ih hs
      refine ⟨?_, by simp [value, above w w hw, eval], ?_⟩
      · rw [stable]
        refine ⟨fun xs => by simp [value, zero w hw], ?_, ?_⟩
        · intro i hi xs
          simp [value, above w i hw hi, above w (i+1) hw (by omega)]
        · intro i
          cases he : e w i
          · simpa [value, he] using combine ws _ _ st st
          · simpa [value, he] using st
      · simpa [corner, value, above w w hw, before w hw] using top
  rw [firstMiss ws b _ aux.1 hp cost, aux.2.1, aux.2.2]
  rfl

#print axioms firstMiss
#print axioms vanishes
end Boundary
