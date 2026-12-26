import Std

/-!
Correctness of deletion using a local list of positive witnesses. Arbitrary
Boolean predicates are allowed, with monotonicity imposed where used.
The file proves the Boolean recursion. DAG costs are counted separately.
-/

namespace LastNot

variable {I : Type}
abbrev Word (I : Type) := I → Bool
abbrev Test (I : Type) := Word I → Bool

def Below (x y : Word I) := ∀ i, x i = true → y i = true
def Increasing (g : Test I) :=
  ∀ ⦃x y⦄, Below x y → g x = true → g y = true

theorem reflWord (x : Word I) : Below x x := fun _ h => h
theorem transWord {x y z : Word I} (h : Below x y) (k : Below y z) :
    Below x z := fun i p => k i (h i p)

def mix (a b g : Test I) (x : Word I) :=
  a x || (b x && !(g x))

def flipAll (x : Word I) : Word I := fun i => !(x i)

theorem frozen {a b g : Test I} (ordered : ∀ x, a x = true → b x = true)
    (x : Word I) : mix a b g x = if g x then a x else b x := by
  have p := ordered x
  unfold mix
  cases ha : a x <;> cases hb : b x <;> cases hg : g x <;> simp_all

variable [DecidableEq I]

def delete (x : Word I) (i : I) : Word I := fun j => if j = i then false else x j

theorem delBelow (x : Word I) (i : I) : Below (delete x i) x := by
  intro j p
  by_cases h : j = i <;> simp_all [delete]

theorem delAbsent {x : Word I} {i : I} (h : x i = false) :
    delete x i = x := by
  funext j
  by_cases e : j = i <;> simp [delete, e, h]

def prune (b g : Test I) : Nat → Test I
  | 0 => b
  | d+1 => fun x =>
    b x && !(g (flipAll (fun i => prune b g d (delete x i))))

theorem passes {b g : Test I} (mg : Increasing g) {x : Word I}
    (yes : b x = true) (low : g x = false) (d : Nat) :
    prune b g d x = true := by
  induction d with
  | zero => exact yes
  | succ d ih =>
    let v := flipAll (fun i => prune b g d (delete x i))
    have sub : Below v x := by
      intro i hi
      cases e : x i
      · simp [v, flipAll, delAbsent e, ih] at hi
      · rfl
    have no : g v = false := by
      cases p : g v with
      | false => rfl
      | true => have h := mg sub p; simp [low] at h
    change (b x && !(g v)) = true
    simp [yes, no]

/-- The list need only cover the B-true words below this particular input. -/
def Covers (b : Test I) (x : Word I) (ws : List (Word I)) :=
  ∀ z, Below z x → b z = true → ∃ w ∈ ws, Below w z ∧ b w = true

theorem rejects {a b g : Test I} (mf : Increasing (mix a b g)) (mg : Increasing g)
    (d : Nat) {x : Word I} (no : mix a b g x = false)
    (ws : List (Word I)) (cover : Covers b x ws) (few : ws.length ≤ d) :
    prune b g d x = false := by
  induction d generalizing x ws with
  | zero =>
    have e : ws = [] := by simpa using few
    subst ws
    cases hb : b x with
    | false => exact hb
    | true =>
      obtain ⟨w, hw, _⟩ := cover x (reflWord x) hb
      simp at hw
  | succ d ih =>
    by_cases bx : b x = true
    · obtain ⟨w, hw, sub, bw⟩ := cover x (reflWord x) bx
      have gw : g w = true := by
        cases e : g w
        · have h := mf sub (by simp [mix, bw, e])
          simp [no] at h
        · rfl
      obtain ⟨left, right, eq⟩ := List.append_of_mem hw
      subst ws
      have len : (left ++ right).length ≤ d := by
        simp at few ⊢
        omega
      let v := flipAll (fun i => prune b g d (delete x i))
      have subV : Below w v := by
        intro i wi
        have cv : Covers b (delete x i) (left ++ right) := by
          intro z hz bz
          obtain ⟨u, hu, hsub, bu⟩ := cover z (transWord hz (delBelow x i)) bz
          have ne : u ≠ w := by
            rintro rfl
            have q := hz i (hsub i wi)
            simp [delete] at q
          exact ⟨u, by simpa [ne] using hu, hsub, bu⟩
        have nx : mix a b g (delete x i) = false := by
          cases p : mix a b g (delete x i) with
          | false => rfl
          | true =>
            have h := mf (delBelow x i) p
            simp [no] at h
        have killed := ih nx _ cv len
        simp [v, flipAll, killed]
      have high := mg subV gw
      change (b x && !(g v)) = false
      simp [high]
    · simp [prune, bx]

theorem recovers {a b g : Test I} (mf : Increasing (mix a b g)) (mg : Increasing g)
    (d : Nat)
    (small : ∀ x, g x = true → a x = false → ∃ ws, Covers b x ws ∧ ws.length ≤ d)
    (x : Word I) : (a x || prune b g d x) = mix a b g x := by
  cases ax : a x
  · cases fx : mix a b g x
    · by_cases bx : b x = true
      · have gx : g x = true := by simpa [mix, bx, ax] using fx
        obtain ⟨ws, cv, len⟩ := small x gx ax
        simp [rejects mf mg d fx ws cv len]
      · cases d <;> simp [prune, bx]
    · have p : b x = true ∧ g x = false := by simpa [mix, ax] using fx
      simp [passes mg p.1 p.2 d]
  · simp [mix, ax]

#print axioms frozen
#print axioms passes
#print axioms rejects
#print axioms recovers

end LastNot
