import Closure

namespace RandomClock

variable {I : Type}

/-- The index survives d deletions. -/
def stays (F G : Support I) : Nat → I → Prop
  | 0, _ => True
  | d+1, i =>
    (∃ j, F i j ∧ stays F G d j) ∧ (∃ j, G i j ∧ stays F G d j)

theorem nested (F G : Support I) (d : Nat) (i : I) :
    stays F G (d+1) i → stays F G d i := by
  induction d generalizing i with
  | zero => exact fun _ => trivial
  | succ d ih =>
    rintro ⟨⟨a,ha,fa⟩,⟨b,hb,gb⟩⟩
    exact ⟨⟨a,ha,ih a fa⟩,⟨b,hb,ih b gb⟩⟩

theorem traceDiff {Q : Word I → Word I} {D : Support I}
    (rows : localRows Q D) {x y : Word I} {i : I} (diff : Q x i ≠ Q y i) :
    ∃ j, D i j ∧ x j ≠ y j := by
  by_contra miss
  exact diff (rows x y i fun j h => by
    by_contra ne
    exact miss ⟨j,h,ne⟩)

/-- All differences in the trimmed part of a mutual path occur at
    surviving positions. A self-intersection would not affect this lemma. -/
theorem trimmed {S P : Word I → Word I} {F G : Support I}
    (sf : localRows S F) (pg : localRows P G)
    (v : Nat → Word I) (T : Nat)
    (fwd : ∀ i < T, S (v i) = v (i+1))
    (rev : ∀ i < T, P (v (i+1)) = v i)
    (d : Nat) {a b : Nat} (ha : d ≤ a) (hb : d ≤ b)
    (ta : a+d ≤ T) (tb : b+d ≤ T)
    (i : I) (diff : v a i ≠ v b i) : stays F G d i := by
  induction d generalizing a b i with
  | zero => trivial
  | succ d ih =>
    have sepa : S (v (a-1)) i ≠ S (v (b-1)) i := by
      rw [fwd (a-1) (by omega), fwd (b-1) (by omega),
        Nat.sub_add_cancel (show 1 ≤ a by omega), Nat.sub_add_cancel (show 1 ≤ b by omega)]
      exact diff
    have sepb : P (v (a+1)) i ≠ P (v (b+1)) i := by
      rw [rev a (by omega), rev b (by omega)]
      exact diff
    obtain ⟨j,hj,dj⟩ := traceDiff sf sepa
    obtain ⟨k,hk,dk⟩ := traceDiff pg sepb
    exact ⟨⟨j,hj,ih (a:=a-1) (b:=b-1) (by omega) (by omega)
      (by omega) (by omega) j dj⟩,
      ⟨k,hk,ih (a:=a+1) (b:=b+1) (by omega) (by omega)
      (by omega) (by omega) k dk⟩⟩

theorem afterExit {S P : Word I → Word I} {F G : Support I}
    (sf : localRows S F) (pg : localRows P G)
    (v : Nat → Word I) (T : Nat)
    (fwd : ∀ i < T, S (v i) = v (i+1))
    (rev : ∀ i < T, P (v (i+1)) = v i)
    (d t : Nat) (left : d ≤ t)
    (exitDiff : ∃ i, ¬stays F G d i ∧ v t i ≠ v d i) : T < t+d := by
  obtain ⟨i,miss,diff⟩ := exitDiff
  by_contra late
  exact miss (trimmed sf pg v T fwd rev d left (le_refl d)
    (by omega) (by omega) i diff)

/-- Two essential names must be separated if their two block variables
    both affect the grouped truth table. The converse uses the
    hypothesis that both original arguments are essential. -/
def essential (f : Bool → Bool → Bool) : Prop :=
  (∃ c, f false c ≠ f true c) ∧ (∃ c, f c false ≠ f c true)

def grouped (f : Bool → Bool → Bool) (a b x y : Bool) : Bool :=
  f (if a then x else y) (if b then x else y)

theorem splitTest {f : Bool → Bool → Bool} (h : essential f) (a b : Bool) :
    essential (grouped f a b) ↔ a ≠ b := by
  unfold essential grouped at *
  cases a <;> cases b <;> simp_all

#print axioms nested
#print axioms trimmed
#print axioms afterExit
#print axioms splitTest

end RandomClock
