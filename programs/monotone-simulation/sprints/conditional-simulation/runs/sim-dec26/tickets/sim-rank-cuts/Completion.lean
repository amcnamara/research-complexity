import Std

/-!
Any code that fixes a certifying word between comparable points
of equal code bounds the depth of a bit-query decision tree.
No hypothesis that the word respects previous queries is used.
-/
namespace Completion

variable {I : Type}

abbrev X (I : Type) := I → Bool
def Below (u v : X I) := ∀ i, u i = true → v i = true
def Increasing (f : X I → Bool) :=
  ∀ u v, Below u v → f u = true → f v = true

structure Certificate (f : X I → Bool) (w : X I → X I) : Prop where
  correct : ∀ x, f (w x) = f x
  no : ∀ x, f x = false → Below x (w x)
  yes : ∀ x, f x = true → Below (w x) x

variable [DecidableEq I]

def pin (x : X I) (i : I) (b : Bool) : X I := fun j => if j = i then b else x j

/-- Leaves decide a constant on the interval. A split reads one free bit
and proves the residual bound on both closed child intervals. -/
inductive Reads (f : X I → Bool) : X I → X I → Nat → Prop
| leaf {u v : X I} {d : Nat} (b : Bool)
    (ok : ∀ x, Below u x → Below x v → f x = b) : Reads f u v d
| split {u v : X I} {d : Nat} (i : I) (hu : u i = false) (hv : v i = true)
    (lo : Reads f u (pin v i false) d)
    (hi : Reads f (pin u i true) v d) : Reads f u v (d+1)

variable {f : X I → Bool} {w : X I → X I} {r : X I → Nat}

omit [DecidableEq I] in
theorem conflict (mono : Increasing f) (c : Certificate f w)
    {u v : X I} (hu : f u = false) (hv : f v = true) :
    ∃ i, w u i = false ∧ w v i = true := by
  apply Classical.byContradiction
  intro bad
  have rev : Below (w v) (w u) := by
    intro i hi
    cases e : w u i with
    | false => exact False.elim (bad ⟨i, e, hi⟩)
    | true => rfl
  have contra := mono _ _ rev ((c.correct v).trans hv)
  rw [c.correct, hu] at contra
  contradiction

variable {code : X I → Nat}

/-- Unordered codes are enough. Neither the word nor its code has to be
a wire of the circuit. The available codes shrink on both branches. -/
theorem tree (mono : Increasing f) (c : Certificate f w)
    (same : ∀ x y, Below x y → code x = code y → w x = w y)
    (d : Nat) (u v : X I) (uv : Below u v) (p : List Nat)
    (size : p.length = d+1)
    (avail : ∀ x, Below u x → Below x v → code x ∈ p) :
    Reads f u v d := by
  induction d generalizing u v p with
  | zero =>
    have single : ∀ a b, a ∈ p → b ∈ p → a = b := by
      cases p with
      | nil => simp at size
      | cons i tail =>
        have empty : tail = [] := by simpa using size
        subst tail
        intro a b ha hb
        exact (List.mem_singleton.mp ha).trans (List.mem_singleton.mp hb).symm
    apply Reads.leaf (f u)
    intro x ux xv
    have eq := single _ _ (avail u (fun _ t => t) uv) (avail x ux xv)
    rw [← c.correct x, ← same u x ux eq, c.correct]
  | succ d ih =>
    cases hu : f u with
    | true =>
      exact Reads.leaf true (fun x ux _ => mono u x ux hu)
    | false =>
      cases hv : f v with
      | false =>
        apply Reads.leaf false
        intro x _ xv
        cases hx : f x with
        | false => rfl
        | true =>
          have a := mono _ _ xv hx
          rw [hv] at a
          contradiction
      | true =>
        obtain ⟨i, a, b⟩ := conflict mono c hu hv
        have ui : u i = false := by
          cases h : u i with
          | false => rfl
          | true => have := c.no _ hu i h; rw [a] at this; contradiction
        have vi : v i = true := c.yes _ hv i b
        have lower : Below u (pin v i false) := by
          intro j hj
          by_cases h : j = i
          · subst j; rw [ui] at hj; contradiction
          · simpa [pin, h] using uv j hj
        have upper : Below (pin u i true) v := by
          intro j hj
          by_cases h : j = i
          · exact h.symm ▸ vi
          · exact uv j (by simpa [pin, h] using hj)
        have down : Below (pin v i false) v := by
          intro j hj
          by_cases h : j = i
          · exact h.symm ▸ vi
          · simpa [pin, h] using hj
        have up : Below u (pin u i true) := by
          intro j hj
          by_cases h : j = i <;> simp [pin, h, hj]
        apply Reads.split i ui vi
        · apply ih _ _ lower (p.erase (code v))
          · rw [List.length_erase_of_mem (avail v uv (fun _ h => h)), size]
            rfl
          intro x ux xd
          have xv : Below x v := fun j h => down j (xd j h)
          have ne : code x ≠ code v := by
            intro eq
            have sw := same x v xv eq
            have yes : f x = true := by rw [← c.correct, sw, c.correct, hv]
            have bad := xd i (c.yes _ yes i (by rw [sw]; exact b))
            simp [pin] at bad
          exact (List.mem_erase_of_ne ne).mpr (avail x ux xv)
        · apply ih _ _ upper (p.erase (code u))
          · rw [List.length_erase_of_mem (avail u (fun _ h => h) uv), size]
            rfl
          intro x ax xv
          have ux : Below u x := fun j h => ax j (up j h)
          have ne : code x ≠ code u := by
            intro eq
            have sw := same u x ux eq.symm
            have no : f x = false := by rw [← c.correct, ← sw, c.correct, hu]
            have bad := c.no _ no i (ax i (by simp [pin]))
            rw [← sw, a] at bad
            contradiction
          exact (List.mem_erase_of_ne ne).mpr (avail x ux xv)

private theorem lex {a b i j d : Nat} (lt : a < b) (cap : i < d) :
    a*d+i < b*d+j := by
  have step := Nat.mul_le_mul_right d (show a + 1 ≤ b from lt)
  rw [Nat.succ_mul] at step
  omega

private theorem unpack {a b i j d : Nat} (ci : i < d) (cj : j < d)
    (eq : a*d+i = b*d+j) : a = b ∧ i = j := by
  have h : a = b := by
    rcases Nat.lt_trichotomy a b with ab | ab | ab
    · exact False.elim ((Nat.ne_of_lt (lex ab ci)) eq)
    · exact ab
    · exact False.elim ((Nat.ne_of_lt (lex ab cj)) eq.symm)
  subst b
  exact ⟨rfl, Nat.add_left_cancel eq⟩

/-- Use one of t slots privately at each point. Across comparable points
of equal rank the same slot and weight index force word equality. -/
theorem slots (mono : Increasing f) (c : Certificate f w)
    (K t d : Nat) (slot idx : X I → Nat)
    (rk : ∀ x, r x < K) (ts : ∀ x, slot x < t) (cap : ∀ x, idx x < d)
    (fixed : ∀ x y, Below x y → r x = r y → slot x = slot y →
      idx x = idx y → w x = w y) :
    Reads f (fun _ => false) (fun _ => true) (K*t*d - 1) := by
  let enc := fun x => (r x * t + slot x) * d + idx x
  have same : ∀ x y, Below x y → enc x = enc y → w x = w y := by
    intro x y xy e
    obtain ⟨a, b⟩ := unpack (cap x) (cap y) e
    obtain ⟨g, h⟩ := unpack (ts x) (ts y) a
    exact fixed x y xy g h b
  have all : ∀ y, enc y ∈ List.range (K*t*d) := by
    intro y
    have h : r y * t + slot y < K*t := lex (j := 0) (rk y) (ts y)
    exact List.mem_range.mpr (lex (j := 0) h (cap y))
  apply tree mono c same _ _ _ (fun _ _ => rfl) (List.range (K*t*d))
  · have pos := List.length_pos_of_mem (all (fun _ => true))
    rw [List.length_range] at pos ⊢
    omega
  · exact fun x _ _ => all x

theorem bands (mono : Increasing f) (c : Certificate f w)
    (K d : Nat) (idx : X I → Nat)
    (rk : ∀ x, r x < K) (cap : ∀ x, idx x < d)
    (fixed : ∀ x y, Below x y → r x = r y → idx x = idx y → w x = w y) :
    Reads f (fun _ => false) (fun _ => true) (K*d - 1) := by
  simpa using slots mono c K 1 d (fun _ => 0) idx rk (fun _ => Nat.zero_lt_one) cap
    (fun x y xy eq _ => fixed x y xy eq)

#print axioms conflict
#print axioms tree
#print axioms slots
#print axioms bands

end Completion
