import Std

/- Adverse tests of a decoder that would use only unanimous bits.
   The two projections below can be single input coordinates. -/
namespace Adverse

variable {V : Type}

def succ (a c : V) (i : V → Bool) (x : V) := if i x then c else a
def pred (z b : V) (j : V → Bool) (x : V) := if j x then b else z

theorem realize (z a b c : V) (i j : V → Bool)
    (az : a ≠ z) (bz : b ≠ z) (cz : c ≠ z)
    (ab : a ≠ b) (cb : c ≠ b)
    (iz : i z = false) (ib : i b = true)
    (jz : j z = false) (ja : j a = false) (jc : j c = true) :
    let s := succ a c i
    let p := pred z b j
    p z = z ∧ s z ≠ z ∧ p (s z) = z ∧
    ∀ x, (x ≠ z ∧ ((p (s x) = x ∧ s (p x) ≠ x) ∨
      (s (p x) = x ∧ p (s x) ≠ x))) ↔ (x = a ∨ x = b ∨ x = c) := by
  let s := succ a c i
  let p := pred z b j
  have sz : s z = a := by simp [s,succ,iz]
  have sb : s b = c := by simp [s,succ,ib]
  have pa : p a = z := by simp [p,pred,ja]
  have pc : p c = b := by simp [p,pred,jc]
  have pz : p z = z := by simp [p,pred,jz]
  have out (x : V) : p (s x) = x ↔ (x = z ∨ x = b) := by
    constructor
    · intro h
      exact (show p (s x) = z ∨ p (s x) = b from by
        unfold p pred; split <;> simp).imp (fun e => h.symm.trans e) (fun e => h.symm.trans e)
    · rintro (rfl|rfl)
      · rw [sz,pa]
      · rw [sb,pc]
  have inc (x : V) : s (p x) = x ↔ (x = a ∨ x = c) := by
    constructor
    · intro h
      exact (show s (p x) = a ∨ s (p x) = c from by
        unfold s succ; split <;> simp).imp (fun e => h.symm.trans e) (fun e => h.symm.trans e)
    · rintro (rfl|rfl)
      · rw [pa,sz]
      · rw [pc,sb]
  refine ⟨pz, (fun e => az (sz.symm.trans e)), (congrArg p sz).trans pa, ?_⟩
  intro x
  change (x ≠ z ∧ ((p (s x) = x ∧ ¬s (p x) = x) ∨
    (s (p x) = x ∧ ¬p (s x) = x))) ↔ _
  rw [out,inc]
  constructor
  · rintro ⟨hx,⟨rfl|e,_⟩|⟨e|e,_⟩⟩
    · exact (hx rfl).elim
    · exact .inr (.inl e)
    · exact .inl e
    · exact .inr (.inr e)
  · rintro (rfl|rfl|rfl)
    · simp [az,ab]
    · simp [bz,Ne.symm ab,Ne.symm cb]
    · simp [cz,cb]


-- Every assignment on five points has a reply consistent with
-- the unanimity rule on each of their ten triples simultaneously.
def vote (a b c d e : Bool) : Bool :=
  decide (3 ≤ a.toNat + b.toNat + c.toNat + d.toNat + e.toNat)

def allowed (v x y z : Bool) : Prop := v = x ∨ v = y ∨ v = z

theorem five (a b c d e : Bool) :
    let v := vote a b c d e
    allowed v a b c ∧ allowed v a b d ∧ allowed v a b e ∧
    allowed v a c d ∧ allowed v a c e ∧ allowed v a d e ∧
    allowed v b c d ∧ allowed v b c e ∧ allowed v b d e ∧ allowed v c d e := by
  unfold allowed
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

#print axioms five
#print axioms realize

end Adverse
