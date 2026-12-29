import Std

/-! The stable active coordinates in the one-exception case of bounds.md.
    The forward rows are signed copies. All backward rows but one are
    exact copies, and the source projection is zero. -/
namespace ExcessCopies

variable {ι : Type} {M L : Nat}

theorem collision (l : List ι) (size : l.length = M)
    (s : Nat → ι) (inside : ∀ k, k ≤ M → s k ∈ l) :
    ∃ u v, u < v ∧ v ≤ M ∧ s u = s v := by
  classical
  induction M generalizing l s with
  | zero =>
    have := inside 0 (Nat.le_refl _)
    simp [List.eq_nil_of_length_eq_zero size] at this
  | succ n ih =>
    by_cases hit : ∃ k, k ≤ n ∧ s (k+1) = s 0
    · obtain ⟨k, hk, eq⟩ := hit
      exact ⟨0, k+1, by omega, by omega, eq.symm⟩
    have len : (l.erase (s 0)).length = n := by
      rw [List.length_erase_of_mem (inside 0 (by omega)), size]
      rfl
    have mem : ∀ k, k ≤ n → s (k+1) ∈ l.erase (s 0) := by
      intro k hk
      have ne : s (k+1) ≠ s 0 := fun h => hit ⟨k, hk, h⟩
      exact (List.mem_erase_of_ne ne).mpr (inside (k+1) (by omega))
    obtain ⟨u,v,hu,hv,h⟩ := ih _ len (fun k => s (k+1)) mem
    exact ⟨u+1,v+1,by omega,by omega,h⟩

def walk (f : ι → ι) (a : ι) : Nat → ι
  | 0 => a
  | n+1 => walk f (f a) n

theorem step (f : ι → ι) (a : ι) (n : Nat) :
    walk f a (n+1) = f (walk f a n) := by
  induction n generalizing a with
  | zero => rfl
  | succ k ih => exact ih (f a)

variable {w : Nat → ι → Bool} {g f : ι → ι} {a : ι}

def Copies (g : ι → ι) (a : ι) (w : Nat → ι → Bool) (L : Nat) :=
  ∀ t, t < L → ∀ i, i ≠ a → w t i = w (t+1) (g i)

theorem reaches (l : List ι) (size : l.length = M) (all : ∀ i, i ∈ l)
    (zero : ∀ i, w 0 i = false) (varies : ∀ i, ∃ t, t ≤ L ∧ w t i = true)
    (copy : Copies g a w L) (i : ι) :
    ∃ k, k ≤ M ∧ walk g i k = a := by
  apply Classical.byContradiction
  intro miss
  obtain ⟨u,v,hu,hv,eq⟩ := collision l size (walk g i) (fun _ _ => all _)
  have next : ∀ t, t < L → ∀ k, k < v →
      w (t+1) (walk g i (k+1)) = w t (walk g i k) := by
    intro t ht k hk
    rw [step]
    exact (copy t ht _ (fun h => miss ⟨k, by omega, h⟩)).symm
  have fixed : ∀ t, t ≤ L → ∀ k, u ≤ k → k < v → w t (walk g i k) = false := by
    intro t
    induction t with
    | zero => exact fun _ _ _ _ => zero _
    | succ t ih =>
      intro ht k lo hi
      have back : ∀ j, u ≤ j → j < v → w (t+1) (walk g i (j+1)) = false :=
        fun j hj hj' => (next t (by omega) j hj').trans (ih (by omega) j hj hj')
      by_cases atStart : k = u
      · rw [atStart, eq]
        obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (n := v) (by omega)
        exact back j (by omega) (by omega)
      obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (n := k) (by omega)
      exact back j (by omega) (by omega)
  obtain ⟨t,ht,onBit⟩ := varies (walk g i u)
  rw [fixed t ht u (by omega) hu] at onBit
  contradiction

theorem shift (copy : Copies g a w L) (k : Nat) (i : ι) (hit : walk g i k = a) :
    ∃ d, d ≤ k ∧ ∀ t, t+d ≤ L → w t i = w (t+d) a := by
  induction k generalizing i with
  | zero =>
    change i = a at hit
    subst i
    exact ⟨0, by omega, fun _ _ => rfl⟩
  | succ k ih =>
    by_cases done : i = a
    · subst i
      exact ⟨0, by omega, fun _ _ => rfl⟩
    obtain ⟨d,le,eq⟩ := ih (g i) hit
    refine ⟨d+1, by omega, ?_⟩
    intro t ht
    rw [copy t (by omega) i done, eq (t+1) (by omega), show t+1+d = t+(d+1) by omega]

def Signed (f : ι → ι) (w : Nat → ι → Bool) (L : Nat) :=
  ∃ flip : ι → Bool, ∀ t, t < L → ∀ i, w (t+1) i = (w t (f i) ^^ flip i)

theorem compare (rows : Signed f w L) (k : Nat) (i : ι)
    (x y : Nat) (hx : x+k ≤ L) (hy : y+k ≤ L) :
    w (x+k) i = w (y+k) i ↔ w x (walk f i k) = w y (walk f i k) := by
  obtain ⟨b,h⟩ := rows
  induction k generalizing i with
  | zero => exact Iff.rfl
  | succ k ih =>
    rw [← Nat.add_assoc, ← Nat.add_assoc, h (x+k) (by omega), h (y+k) (by omega),
        Bool.xor_left_inj]
    exact ih (f i) (by omega) (by omega)

theorem twice : ∀ x y z : Bool, (x = y ↔ y = z) → x = z := by decide

theorem short (l : List ι) (size : l.length = M) (all : ∀ i, i ∈ l)
    (zero : ∀ i, w 0 i = false) (varies : ∀ i, ∃ t, t ≤ L ∧ w t i = true)
    (copy : Copies g a w L) (rows : Signed f w L)
    (simple : ∀ s t, s < t → t ≤ L → w s ≠ w t) :
    L < 3*M := by
  obtain ⟨u,v,hu,hv,eq⟩ := collision l size (walk f a) (fun _ _ => all _)
  apply Classical.byContradiction
  intro long
  let p := v-u
  have split : u+p = v := by unfold p; omega
  apply simple u (u+2*p) (by omega) (by omega)
  funext i
  obtain ⟨k,hk,hit⟩ := reaches l size all zero varies copy i
  obtain ⟨d,hd,h⟩ := shift copy k i hit
  rw [h u (by omega), h (u+2*p) (by omega)]
  have first := compare rows u a d (d+p) (by omega) (by omega)
  have second := compare rows v a d (d+p) (by omega) (by omega)
  rw [eq, show d+u = u+d by omega, show d+p+u = d+v by omega] at first
  rw [show d+p+v = u+2*p+d by omega] at second
  exact twice _ _ _ (first.trans second.symm)

#print axioms short
end ExcessCopies
